import React, { useState, useEffect, useCallback, useRef } from 'react';
import { 
  StyleSheet, View, Text, SafeAreaView, ActivityIndicator, 
  FlatList, TextInput, TouchableOpacity, KeyboardAvoidingView, Platform 
} from 'react-native';
import { StatusBar } from 'expo-status-bar';
import PlanCard from './components/PlanCard';

const SERVER_IP = '192.168.0.101'; // Replace with your machine's LAN IP
const WEBSOCKET_URL = `ws://${SERVER_IP}:8000/ws/chat`;

export default function App() {
  const [messages, setMessages] = useState([]);
  const [text, setText] = useState('');
  const [isThinking, setIsThinking] = useState(false);
  const [thinkingLog, setThinkingLog] = useState('');
  const [currentPlan, setCurrentPlan] = useState(null);
  const ws = useRef(null);
  const flatListRef = useRef(null);

  useEffect(() => {
    connectWebSocket();
    return () => {
      if (ws.current) ws.current.close();
    };
  }, []);

  const connectWebSocket = () => {
    ws.current = new WebSocket(WEBSOCKET_URL);

    ws.current.onopen = () => {
      console.log('Connected to WebSocket');
    };

    ws.current.onmessage = (e) => {
      try {
        const data = JSON.parse(e.data);
        
        if (data.type === 'log') {
          setIsThinking(true);
          setThinkingLog(prev => `${prev}\n[${data.agent}]: ${data.content}`);
        } else if (data.type === 'response') {
          setIsThinking(false);
          setThinkingLog('');
          
          // Check if response contains a JSON block for plan
          if (data.content.includes('```json')) {
              try {
                  const jsonMatch = data.content.match(/```json\n([\s\S]*?)\n```/);
                  if (jsonMatch && jsonMatch[1]) {
                      const plan = JSON.parse(jsonMatch[1]);
                      setCurrentPlan(plan);
                  }
              } catch (e) {
                  console.log("Failed to parse plan JSON", e);
              }
          }

          const receivedMsg = {
              _id: Math.random().toString(),
              text: data.content,
              createdAt: new Date(),
              user: { _id: 2, name: 'Evidenced AI' },
          };
          setMessages(prev => [receivedMsg, ...prev]);
        } else if (data.type === 'status' && data.content === 'Done') {
            setIsThinking(false);
        } else if (data.type === 'error') {
            setIsThinking(false);
            setThinkingLog('');
            
            const errorMsg = {
                _id: Math.random().toString(),
                text: `Error: ${data.content}`,
                createdAt: new Date(),
                user: { _id: 2, name: 'System' },
                system: true
            };
            setMessages(prev => [errorMsg, ...prev]);
        }
      } catch (err) {
          console.log("Error parsing WS message", err);
      }
    };

    ws.current.onerror = (e) => {
      console.log('WebSocket error', e);
    };
  };

  const handleSend = () => {
    if (!text.trim()) return;
    
    const newMsg = {
        _id: Math.random().toString(),
        text: text,
        createdAt: new Date(),
        user: { _id: 1, name: 'User' },
    };
    
    setMessages(prev => [newMsg, ...prev]);
    
    if (ws.current && ws.current.readyState === WebSocket.OPEN) {
        ws.current.send(JSON.stringify({ message: text }));
        setThinkingLog(''); 
    } else {
        console.log('WebSocket not connected');
        connectWebSocket();
    }
    setText('');
  };

  const renderItem = ({ item }) => {
      const isUser = item.user._id === 1;
      const isSystem = item.system;
      
      return (
          <View style={[
              styles.bubbleContainer, 
              isUser ? styles.rightBubble : styles.leftBubble
          ]}>
              <View style={[
                  styles.bubble,
                  isUser ? styles.rightBubbleBackground : 
                  isSystem ? styles.systemBubbleBackground : styles.leftBubbleBackground
              ]}>
                  <Text style={[
                      isUser ? styles.rightBubbleText : styles.leftBubbleText,
                      isSystem && styles.systemBubbleText
                  ]}>
                      {item.text}
                  </Text>
              </View>
          </View>
      );
  };

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar style="auto" />
      <View style={styles.header}>
          <Text style={styles.headerTitle}>Evidenced.AI</Text>
      </View>
      
      {currentPlan && (
          <View style={styles.planContainer}>
              <PlanCard plan={currentPlan} />
          </View>
      )}

      <FlatList
          ref={flatListRef}
          data={messages}
          renderItem={renderItem}
          keyExtractor={item => item._id}
          inverted={true}
          contentContainerStyle={styles.listContent}
      />

      {isThinking && (
        <View style={styles.thinkingContainer}>
          <ActivityIndicator size="small" color="#0000ff" />
          <Text style={styles.thinkingText}>Consilium is debating...</Text>
          {thinkingLog ? (
              <Text style={styles.logText} numberOfLines={3}>{thinkingLog.trim().split('\n').pop()}</Text>
          ) : null}
        </View>
      )}

      <KeyboardAvoidingView 
          behavior={Platform.OS === "ios" ? "padding" : "height"}
          keyboardVerticalOffset={Platform.OS === "ios" ? 60 : 0}
          style={styles.inputContainer}
      >
          <TextInput
              style={styles.input}
              value={text}
              onChangeText={setText}
              placeholder="Type a message..."
              onSubmitEditing={handleSend}
          />
          <TouchableOpacity onPress={handleSend} style={styles.sendButton}>
              <Text style={styles.sendButtonText}>Send</Text>
          </TouchableOpacity>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  header: {
      padding: 15,
      borderBottomWidth: 1,
      borderBottomColor: '#eee',
      alignItems: 'center'
  },
  headerTitle: {
      fontSize: 18,
      fontWeight: 'bold'
  },
  planContainer: {
      height: 200, 
  },
  listContent: {
      padding: 10,
  },
  bubbleContainer: {
      marginVertical: 5,
      width: '100%',
      flexDirection: 'row',
  },
  rightBubble: {
      justifyContent: 'flex-end',
  },
  leftBubble: {
      justifyContent: 'flex-start',
  },
  bubble: {
      maxWidth: '80%',
      padding: 10,
      borderRadius: 15,
  },
  rightBubbleBackground: {
      backgroundColor: '#0084ff',
      borderBottomRightRadius: 2,
  },
  leftBubbleBackground: {
      backgroundColor: '#f0f0f0',
      borderBottomLeftRadius: 2,
  },
  systemBubbleBackground: {
      backgroundColor: '#ffebee',
      borderBottomLeftRadius: 2,
      borderWidth: 1,
      borderColor: '#ffcdd2'
  },
  rightBubbleText: {
      color: '#fff',
  },
  leftBubbleText: {
      color: '#000',
  },
  systemBubbleText: {
      color: '#c62828'
  },
  thinkingContainer: {
    padding: 10,
    backgroundColor: '#f8f9fa',
    margin: 10,
    borderRadius: 10,
    borderWidth: 1,
    borderColor: '#eee'
  },
  thinkingText: {
      fontSize: 12,
      fontWeight: 'bold',
      color: '#666',
      marginBottom: 5
  },
  logText: {
      fontSize: 10,
      color: '#888',
      fontFamily: 'Courier'
  },
  inputContainer: {
      flexDirection: 'row',
      padding: 10,
      borderTopWidth: 1,
      borderTopColor: '#eee',
      alignItems: 'center',
      backgroundColor: '#fff',
  },
  input: {
      flex: 1,
      borderWidth: 1,
      borderColor: '#ddd',
      borderRadius: 20,
      paddingHorizontal: 15,
      paddingVertical: 8,
      marginRight: 10,
      backgroundColor: '#f9f9f9',
  },
  sendButton: {
      padding: 10,
  },
  sendButtonText: {
      color: '#0084ff',
      fontWeight: 'bold',
  }
});
