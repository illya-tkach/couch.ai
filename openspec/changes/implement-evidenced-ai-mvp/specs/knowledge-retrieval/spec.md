## ADDED Requirements
### Requirement: Scientific Grounding (RAG)
The system SHALL use retrieval-augmented generation to answer health questions based on provided scientific documents.

#### Scenario: Citation in Advice
- **WHEN** the system recommends a specific diet protocol
- **THEN** it provides a citation or reference to the underlying scientific document

### Requirement: Knowledge Ingestion
The system MUST be able to ingest PDF documents and index them for semantic search.

#### Scenario: Document Indexing
- **WHEN** a new PDF guideline is added to the knowledge base
- **THEN** it is chunked, embedded, and searchable by the agents

