# Evidenced.AI - Fitness Coach

Evidenced.AI is a multi-agent fitness coaching system that provides personalized workout and nutrition plans grounded in scientific evidence. The system employs a team of specialized AI agents that collaborate to design safe, effective, and scientifically-backed fitness regimes.

## Architecture

The system is built using a modern Python stack designed for reliable agentic workflows:

-   **Backend Framework**: [FastAPI](https://fastapi.tiangolo.com/) for high-performance API and WebSocket handling.
-   **Agent Orchestration**: [LangGraph](https://langchain-ai.github.io/langgraph/) for managing the stateful, cyclic workflow between agents.
-   **LLM Integration**: [LangChain](https://www.langchain.com/) for interfacing with LLMs (Anthropic Claude 3 or OpenAI GPT-4).
-   **RAG (Retrieval Augmented Generation)**: Used by the Researcher agent to access specific scientific guidelines.

### System Flow
The application uses a **State Graph** to manage the flow of information. User requests enter the graph and are passed between nodes (agents) until a final, validated response is produced.

## Multi-Agent System

The core of the project is a team of four distinct agents, each with a specific persona and set of responsibilities:

### 1. Dr. Science (The Researcher)
-   **Role**: Scientific Authority & Safety Officer.
-   **Responsibility**: The entry point for requests. Dr. Science researches relevant scientific literature and safety guidelines using RAG. He does not write plans but provides the evidence-based constraints and safety protocols that other agents must follow.
-   **Tools**: `consult_guidelines`

### 2. Coach Carter (The Strategist)
-   **Role**: Head Coach.
-   **Responsibility**: Designs specific workout routines based on the user's goals and the scientific constraints provided by Dr. Science. He focuses on metrics and progression.
-   **Tools**: `calculate_1rm`, `calculate_target_heart_rate`, `calculate_bmi`

### 3. The Nutritionist (The Dietitian)
-   **Role**: Dietary Expert.
-   **Responsibility**: Creates meal plans that complement the workout strategy. Focuses on whole foods and sustainable nutrition aligned with caloric needs.
-   **Tools**: `search_food_database`, `calculate_bmr`

### 4. The Critic (Quality Assurance)
-   **Role**: Reviewer.
-   **Responsibility**: The final gatekeeper. The Critic reviews the complete plan (Workout + Diet) against the safety guidelines established by Dr. Science.
    -   **Process**: If the plan is safe, it is **APPROVED**. If it violates guidelines or ignores injuries, it is **REJECTED** and sent back to Coach Carter for revision.

## Functionality & Use Cases

-   **Personalized Workout Plans**: specific exercises, sets, and reps based on fitness level (BMI, 1RM estimates).
-   **Nutrition Planning**: Meal suggestions and caloric targets (BMR) aligned with fitness goals.
-   **Safety Checks**: Automated review to ensure plans don't contradict medical/scientific advice (e.g., avoiding certain loads for specific injuries).
-   **Real-Time Thinking**: The WebSocket interface streams the internal "thought process" of each agent, showing the user how their plan is being constructed.

## How to Run

### Prerequisites
-   Python 3.10 or higher
-   `pip`
-   An API Key for **Anthropic** (Recommended) or **OpenAI**.

### Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd fitness-couch
    ```

2.  Navigate to the backend directory:
    ```bash
    cd backend
    ```

3.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Configuration

You need to set up your environment variables. You can export them directly in your shell:

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
# OR if using OpenAI
export OPENAI_API_KEY="sk-..."
```

Optionally, you can create a `.env` file in the `backend/app` directory.

### Launching the Application

Run the FastAPI server using `uvicorn`:

```bash
uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`.

### Usage

-   **WebSocket API**: Connect to `ws://localhost:8000/ws/chat` to send messages and receive streamed agent responses.
-   **Health Check**: Visit `http://localhost:8000/health` to verify the server is running.

