# 🥗 FridgeMystery – AI-Powered Anti-Waste Meal Planner

**FridgeMystery** is an AI-powered meal planning application designed to reduce food waste by helping users turn available fridge ingredients into delicious recipes.

Users can upload an image of their available ingredients. The application uses AI to identify ingredients and generate recipe suggestions based on what they already have.

## 🚀 Live Application

[**Open FridgeMystery – Live Demo**](http://fridgemystery-alb-sg-1534625286.ap-southeast-2.elb.amazonaws.com:8502/)

## ✨ Features

- **AI Ingredient Detection:** Upload an image of fridge ingredients and identify available food items.
- **AI Recipe Generation:** Generate recipes based on detected ingredients.
- **Food Waste Reduction:** Encourage users to use ingredients they already have.
- **Simple User Interface:** Easy-to-use interface built with Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| Groq AI | Ingredient detection and recipe generation |
| Docker | Containerization |
| Amazon ECR | Docker image storage |
| Amazon ECS Fargate | Container deployment |
| AWS Secrets Manager | Secure API key management |
| Application Load Balancer | Public application access |
| GitHub Actions | CI/CD automation |

## 🏗️ Deployment Architecture

The application follows this deployment workflow:

```text
Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    v
Docker Build
    |
    v
Amazon ECR
    |
    v
Amazon ECS Fargate
    |
    v
Application Load Balancer
    |
    v
Live FridgeMystery Application
```

## 🐳 Run Locally Using Docker

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Ai-App
```

### 2. Create an environment file

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your actual API key to GitHub.

### 3. Build the Docker image

```bash
docker build -t fridgemystery .
```

### 4. Run the container

```bash
docker run -d \
  -p 8501:8501 \
  --env-file .env \
  --name fridgemystery \
  fridgemystery
```

### 5. Open the application

Visit:

```text
http://localhost:8501
```

## ⚙️ CI/CD Pipeline

GitHub Actions automates the deployment process whenever changes are pushed to the `main` branch.

The pipeline performs the following steps:

1. Checks out the latest source code.
2. Configures AWS credentials using GitHub Secrets.
3. Authenticates with Amazon ECR.
4. Builds the Docker image.
5. Pushes the image to Amazon ECR using a unique Git commit SHA tag and the `latest` tag.
6. Renders the ECS task definition with the new image.
7. Registers and deploys the updated task definition to Amazon ECS.
8. Waits for the ECS service to become stable.

### GitHub Repository Secrets

The following GitHub Actions secrets are required:

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`

The Groq API key is securely retrieved by ECS from AWS Secrets Manager rather than being stored in the GitHub repository.

## ☁️ AWS Deployment Details

| AWS Service | Configuration |
|---|---|
| Region | ap-southeast-2 (Sydney) |
| Container Registry | Amazon ECR |
| Container Platform | Amazon ECS Fargate |
| ECS Cluster | fridgemystery-cluster |
| ECS Service | fridgemystery-task-service |
| Container Port | 8501 |
| Public Listener Port | 8502 |

## 🔐 Security

- API credentials are stored in AWS Secrets Manager.
- `.env` files are excluded from Git using `.gitignore`.
- Docker build context excludes sensitive files through `.dockerignore`.
- AWS credentials are stored as GitHub Actions secrets.

## 🎯 Project Objective

The main objective of FridgeMystery is to combine artificial intelligence and cloud technologies to provide a practical solution for reducing household food waste while demonstrating modern DevOps practices, containerization, and automated cloud deployment.

---

**Developed as an AI-powered application and deployed using AWS cloud infrastructure and CI/CD automation.**
