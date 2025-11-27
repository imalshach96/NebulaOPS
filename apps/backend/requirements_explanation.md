# Understanding Requirements.txt for DigitalCalmSL Backend

This document explains the Python packages we need for our digital wellbeing app in simple terms.

## Core Packages

### 1. FastAPI
```
fastapi==0.104.1
```
Think of FastAPI as a tool that helps us build our app's backend quickly and efficiently. It's like a kitchen where we prepare all the data and features that our mobile app needs.

### 2. Uvicorn
```
uvicorn==0.24.0
```
Uvicorn is like a waiter that serves our FastAPI application. It makes sure our app is running and accessible to users.

## Data Handling

### 3. Pydantic
```
pydantic==2.4.2
```
Pydantic is like a quality control inspector. It makes sure all the data in our app (like user information or app usage stats) is correct and in the right format.

### 4. SQLAlchemy
```
sqlalchemy==2.0.23
```
SQLAlchemy is like a librarian for our database. It helps us store and retrieve information (like user data and app usage statistics) in an organized way.

## Security Packages

### 5. Python-Jose
```
python-jose[cryptography]==3.3.0
```
This is like a security guard that makes sure only authorized users can access their data. It handles user login and keeps sessions secure.

### 6. Passlib
```
passlib[bcrypt]==1.7.4
```
Think of Passlib as a safe for passwords. It makes sure user passwords are stored securely and can't be easily stolen.

## Additional Tools

### 7. Python-Dotenv
```
python-dotenv==1.0.0
```
This is like a secure notepad for keeping our app's secret information (like database passwords and API keys) safe and organized.

### 8. Python-Multipart
```
python-multipart==0.0.6
```
This helps our app handle different types of data that users might send, like forms or files.

## AI and Integration

### 9. Langchain
```
langchain==0.0.330
```
Langchain is our AI assistant. It helps analyze user behavior and provide personalized recommendations for digital wellbeing.

### 10. Firebase Admin
```
firebase-admin==6.2.0
```
Firebase Admin helps us connect with Google's Firebase services, which we use for various features like notifications and real-time updates.

## How to Use

1. Make sure Python is installed on your computer
2. Create a virtual environment:
   ```
   python -m venv .venv
   ```
3. Activate the virtual environment:
   # Understanding Requirements and Integrations for DigitalCalmSL Backend

   This guide explains the main Python packages and the cloud/AI services we plan to use for the DigitalCalmSL backend in simple, beginner-friendly terms. It also includes short setup notes and the environment variables you will need.

   ---

   ## Core Python Packages (short recap)

   - FastAPI — web framework for building the backend API.
   - Uvicorn — ASGI server to run FastAPI.
   - Pydantic — data validation and parsing.
   - SQLAlchemy — ORM for database access.
   - python-dotenv — load environment variables from a `.env` file.

   These are installed from `requirements.txt` and let us run a clean, typed API server.

   ---

   ## Cloud & AI Services (what we will use and why)

   Below are the additional technologies you asked to include. Each section contains a simple explanation, why we pick it, and minimal setup notes (env vars and quick start tips).

   ### 1) Google Firebase

   What it is:
   - Firebase is a Google-backed platform providing features like Authentication, Cloud Messaging (FCM), Realtime Database, and Firestore.

   Why we use it:
   - Fast setup for auth, push notifications, and realtime sync between mobile clients and backend.
   - Well supported on mobile (Expo/React Native) and server (via `firebase-admin`).

   Beginner setup notes:
   - Add `firebase-admin` in `requirements.txt` (server) and the Firebase JS SDK on the frontend.
   - Generate a Firebase service account JSON for server access and store its path or content in an environment variable: `GOOGLE_APPLICATION_CREDENTIALS` or `FIREBASE_SERVICE_ACCOUNT`.
   - Env examples:
      - FIREBASE_PROJECT_ID=your-project-id
      - FIREBASE_SERVICE_ACCOUNT=/path/to/serviceAccount.json

   Typical uses in this project:
   - Notifications (FCM) to mobile app
   - Optional lightweight realtime features using Firestore or Realtime Database for quick sync

   Security note: keep the service account file secret and never bundle it in the mobile app.

   ### 2) Firestore & Realtime Database

   What they are:
   - Firestore: document database for structured, queryable storage.
   - Realtime Database: low-latency JSON tree database for instant sync (good for chat-like features).

   Why we use them:
   - Firestore for analytics snapshots, user preferences, and fast reads from mobile.
   - Realtime DB for instant chat-like experiences or status updates if very low latency is needed.

   Beginner tips:
   - Use Firestore when you need structured queries and offline support.
   - Use Realtime DB when heartbeat/low-latency is more important than complex queries.

   Env examples:
      - FIREBASE_FIRESTORE_EMULATOR_HOST=localhost:8080  (for local testing)

   Integration example (server): use `firebase_admin` to access Firestore and Realtime DB from FastAPI services.

   ### 3) Vertex AI (Google Cloud)

   What it is:
   - Vertex AI is Google Cloud's managed ML platform — it runs models, fine-tunes, deploys endpoints, and gives managed access to large models.

   Why we use it:
   - Production-grade model hosting and fine-tuning if we want to run heavier or private models.
   - It integrates well with other GCP services and helps deploy models securely.

   Beginner setup notes:
   - Use Vertex for heavier inference tasks or when you want Google-managed scaling.
   - Minimal env vars:
      - VERTEX_PROJECT=your-gcp-project-id
      - VERTEX_LOCATION=us-central1
      - GOOGLE_APPLICATION_CREDENTIALS=/path/to/gcp-service-account.json

   Quick start: call Vertex endpoints from backend service `services/ai_service.py` using Google Cloud SDK or REST.

   ### 4) LangChain

   What it is:
   - LangChain is a framework for building agentic and chain-based LLM applications — it helps orchestrate prompts, memory, tools and chaining of model calls.

   Why we use it:
   - Makes implementation of Orchestration Agent and sub-agents easier and structured.
   - Supports plugging different LLM providers (OpenAI, Vertex, etc.) and tools (retrieval, search, databases).

   Beginner setup notes:
   - Install `langchain` in backend requirements when you want advanced agent flows.
   - Configure the LLM provider credentials via env vars (e.g., `OPENAI_API_KEY` or GCP credentials for Vertex integration).

   Env examples:
      - OPENAI_API_KEY=sk-...
      - VERTEX_PROJECT=...

   Usage example: use LangChain to create a high-level Orchestration Agent that routes user messages to the Distraction or Wellness sub-agents.

   ### 5) Neo4j Aura (Ontology DB)

   What it is:
   - Neo4j is a graph database. Neo4j Aura is the managed cloud service by Neo4j.

   Why we use it:
   - Excellent for storing and querying relationships (ontology of apps, behaviors, recommendations, user relationships, etc.).
   - Useful for richer queries such as "find similar distraction patterns among users" or "find recommended sequences of actions." 

   Beginner setup notes:
   - Use the official `neo4j` Python driver on the backend.
   - Store the connection details in env vars:
      - NEO4J_URI=neo4j+s://your-instance.databases.neo4j.io
      - NEO4J_USER=neo4j
      - NEO4J_PASSWORD=your-password

   Usage pattern: call Neo4j from a service like `services/ontology_service.py` to fetch and store graph nodes and relationships.

   ---

   ## Quick Integration Checklist (practical next steps)

   1. Add integrations to `requirements.txt` on the backend:

   ```
   fastapi
   uvicorn
   python-dotenv
   sqlalchemy
   firebase-admin
   langchain
   neo4j
   # (other libraries as needed)
   ```

   2. Add required environment variables to `apps/backend/app/.env` (or to your deployment environment):

   ```
   # Firebase
   FIREBASE_PROJECT_ID=your-project-id
   FIREBASE_SERVICE_ACCOUNT=/path/to/firebase-service-account.json

   # Vertex AI
   VERTEX_PROJECT=your-gcp-project-id
   VERTEX_LOCATION=us-central1
   GOOGLE_APPLICATION_CREDENTIALS=/path/to/gcp-service-account.json

   # Neo4j Aura
   NEO4J_URI=neo4j+s://your-instance.databases.neo4j.io
   NEO4J_USER=neo4j
   NEO4J_PASSWORD=your-password

   # Optional for LangChain / LLM providers
   OPENAI_API_KEY=sk-...
   ```

   3. Implement small service wrappers in `app/services/`:
   - `firebase_service.py` — initialize `firebase_admin` and expose Firestore/Realtime helpers.
   - `vertex_service.py` — wrapper to call Vertex AI endpoints for heavy model inference.
   - `langchain_service.py` — initialize LangChain chains/agents connecting Vertex/OpenAI.
   - `neo4j_service.py` — helper to run Cypher queries against Neo4j Aura.

   4. Local testing tips:
   - Use Firestore/Realtime emulators for local testing when possible.
   - Use Neo4j Sandbox or a test Aura instance for development.

   5. Security and privacy reminders:
   - Keep service account files and secrets out of source control.
   - Use environment variables / secrets manager in production.

   ---

   If you want, I can now:

   1. Add these env variables to your `apps/backend/app/.env` file (I can update it for you),
   2. Create starter service wrappers for `firebase_service.py`, `neo4j_service.py`, and `vertex_service.py`, or
   3. Show how to wire LangChain to Vertex AI in a small example.

   Tell me which next step you'd like and I'll implement it.
