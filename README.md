# ??? CyberLab

### Open Source Cybersecurity Training & Vulnerable Environment Platform

<p align="center">

**Build. Attack. Learn. Defend.**

An open-source platform for creating, deploying, managing, and practicing cybersecurity exercises in isolated and controlled environments.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Labs-2496ED?logo=docker&logoColor=white)](https://docker.com)
[![React](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react&logoColor=black)](https://react.dev)
[![Status](https://img.shields.io/badge/status-in%20development-orange)]()

</p>

---

## ?? Overview

CyberLab is an open-source cybersecurity training platform designed to provide realistic, controlled, and reproducible environments for ethical hacking and defensive security education.

The platform allows cybersecurity enthusiasts, students, developers, and security professionals to deploy intentionally vulnerable machines, perform authorized security assessments, understand common vulnerabilities, and learn how to mitigate them.

Instead of manually configuring virtual machines and vulnerable applications, CyberLab aims to provide a centralized environment where users can create, manage, access, and destroy cybersecurity laboratories.

### ?? Main Objectives

- Provide reproducible cybersecurity training environments.
- Simplify the deployment of vulnerable machines.
- Offer practical exercises based on real-world security scenarios.
- Support offensive and defensive security learning.
- Provide isolated environments for authorized security testing.
- Encourage open-source collaboration and community-created laboratories.
- Help developers understand vulnerabilities and their remediation.

> CyberLab is designed exclusively for educational purposes and authorized security testing. All intentionally vulnerable environments must operate within controlled and isolated laboratory networks.

---

## ? Key Features

### ??? Laboratory Management

Manage cybersecurity environments from a centralized interface.

- Create and deploy laboratories.
- Start, stop, and restart environments.
- Monitor laboratory status.
- Manage container resources.
- Automatically clean up expired environments.
- Isolate laboratory instances.

### ?? Vulnerable Machines

Practice with intentionally vulnerable systems covering different cybersecurity domains.

| Category | Example scenarios | Difficulty |
|---|---|---|
| Web Security | SQL Injection, XSS | Beginner - Advanced |
| API Security | BOLA, Broken Authentication | Intermediate - Advanced |
| Linux Security | Misconfigurations, Privilege Escalation | Intermediate - Advanced |
| Network Security | Exposed Services, Insecure Protocols | Beginner - Advanced |
| Authentication | Weak Access Controls | Beginner - Intermediate |
| Cloud Security | IAM Misconfigurations | Intermediate - Advanced |

### ?? Attack Playground

An interactive environment where users can perform authorized security exercises.

Planned capabilities:

- Laboratory access.
- Isolated terminal sessions.
- Exercise instructions.
- Challenge objectives.
- Evidence collection.
- Automated challenge validation.

### ?? Challenge System

An educational challenge system inspired by Capture The Flag (CTF) platforms.

- Flag-based challenges.
- Difficulty levels.
- Points and scoring.
- Challenge completion tracking.
- Learning progression.
- Achievement system.

### ?? Security Reports

Generate reports containing:

- Identified vulnerabilities.
- Affected laboratory components.
- Severity classification.
- Technical evidence.
- Recommended mitigations.
- Exercise completion results.

### ?? Community Labs

Allow the community to contribute new laboratories and educational scenarios.

- Custom laboratory templates.
- Community submissions.
- Reviewed laboratory definitions.
- Documentation standards.
- Versioned challenge releases.

---

## ??? System Architecture

CyberLab follows a modular architecture designed to separate the user interface, application logic, laboratory orchestration, and isolated execution environments.

### High-Level Architecture

```mermaid
flowchart TB
    USER["?? User"]
    WEB["?? CyberLab Web Interface"]

    API["?? FastAPI Backend"]

    AUTH["Authentication Module"]
    LAB["Laboratory Manager"]
    CHALLENGE["Challenge Engine"]
    REPORT["Reporting Engine"]

    DB[("PostgreSQL")]
    REDIS[("Redis - Optional")]

    DOCKER["Docker Orchestrator"]

    LABS["Isolated Laboratory Network"]

    VM1["Web Security Lab"]
    VM2["API Security Lab"]
    VM3["Linux Security Lab"]
    VM4["Network Security Lab"]

    USER --> WEB
    WEB --> API

    API --> AUTH
    API --> LAB
    API --> CHALLENGE
    API --> REPORT

    AUTH --> DB
    CHALLENGE --> DB
    REPORT --> DB

    LAB --> REDIS
    LAB --> DOCKER

    DOCKER --> LABS

    LABS --> VM1
    LABS --> VM2
    LABS --> VM3
    LABS --> VM4
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Web Interface | User dashboard and laboratory management |
| FastAPI | REST API and application logic |
| Authentication | User identity and access management |
| Laboratory Manager | Environment lifecycle management |
| Challenge Engine | Exercises, flags, and scoring |
| Reporting Engine | Security reports and evidence |
| PostgreSQL | Persistent application data |
| Redis | Optional task queue and temporary state |
| Docker | Isolated laboratory execution |

---

## ?? Laboratory Lifecycle

Each laboratory follows a controlled lifecycle.

```mermaid
stateDiagram-v2
    [*] --> Created

    Created --> Validating
    Validating --> Ready: Validation successful
    Validating --> Failed: Validation error

    Ready --> Starting
    Starting --> Running: Environment available
    Starting --> Failed: Startup error

    Running --> Stopping
    Stopping --> Stopped

    Stopped --> Starting: Restart
    Stopped --> Destroying

    Running --> Destroying
    Failed --> Destroying

    Destroying --> Destroyed
    Destroyed --> [*]
```

### Laboratory Isolation

Security isolation is a fundamental requirement.

Every laboratory should:

- Run inside a dedicated Docker network.
- Avoid access to external production systems.
- Use restricted container privileges.
- Apply CPU and memory limits.
- Avoid mounting sensitive host directories.
- Use temporary credentials and test data.
- Have an automatic cleanup mechanism.

CyberLab must never allow a laboratory definition to execute arbitrary host commands or gain unrestricted access to the Docker host.

---

## ?? Technology Stack

### Backend

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | REST API |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Alembic | Database migrations |
| Pytest | Automated testing |

### Frontend

| Technology | Purpose |
|---|---|
| React | User interface |
| TypeScript | Type safety |
| Vite | Development and build tooling |
| Tailwind CSS | Styling |
| Axios | API communication |

### Infrastructure

| Technology | Purpose |
|---|---|
| Docker | Laboratory containers |
| Docker Compose | Local orchestration |
| PostgreSQL | Database |
| Redis | Background tasks (optional) |
| GitHub Actions | CI/CD |

---

## ?? Project Structure

Proposed repository organization:

```text
cyberlab/
³
ÃÄÄ backend/
³   ÃÄÄ app/
³   ³   ÃÄÄ api/
³   ³   ³   ÀÄÄ v1/
³   ³   ³       ÃÄÄ auth.py
³   ³   ³       ÃÄÄ laboratories.py
³   ³   ³       ÃÄÄ challenges.py
³   ³   ³       ÀÄÄ reports.py
³   ³   ³
³   ³   ÃÄÄ core/
³   ³   ³   ÃÄÄ config.py
³   ³   ³   ÃÄÄ security.py
³   ³   ³   ÀÄÄ permissions.py
³   ³   ³
³   ³   ÃÄÄ models/
³   ³   ÃÄÄ schemas/
³   ³   ÃÄÄ services/
³   ³   ³   ÃÄÄ lab_manager.py
³   ³   ³   ÃÄÄ docker_service.py
³   ³   ³   ÀÄÄ challenge_engine.py
³   ³   ³
³   ³   ÃÄÄ db/
³   ³   ÀÄÄ main.py
³   ³
³   ÃÄÄ tests/
³   ÃÄÄ requirements.txt
³   ÀÄÄ Dockerfile
³
ÃÄÄ frontend/
³   ÃÄÄ src/
³   ³   ÃÄÄ components/
³   ³   ÃÄÄ pages/
³   ³   ÃÄÄ hooks/
³   ³   ÃÄÄ services/
³   ³   ÃÄÄ layouts/
³   ³   ÀÄÄ types/
³   ³
³   ÃÄÄ public/
³   ÃÄÄ package.json
³   ÀÄÄ Dockerfile
³
ÃÄÄ labs/
³   ÃÄÄ web-security/
³   ³   ÃÄÄ sql-injection/
³   ³   ÀÄÄ xss/
³   ³
³   ÃÄÄ api-security/
³   ³   ÃÄÄ bola/
³   ³   ÀÄÄ authentication/
³   ³
³   ÃÄÄ linux-security/
³   ÃÄÄ network-security/
³   ÀÄÄ cloud-security/
³
ÃÄÄ docs/
³   ÃÄÄ architecture/
³   ÃÄÄ installation/
³   ÃÄÄ development/
³   ÃÄÄ security/
³   ÀÄÄ contributing/
³
ÃÄÄ scripts/
³
ÃÄÄ .github/
³   ÃÄÄ ISSUE_TEMPLATE/
³   ÃÄÄ PULL_REQUEST_TEMPLATE.md
³   ÀÄÄ workflows/
³       ÃÄÄ backend-tests.yml
³       ÀÄÄ frontend-tests.yml
³
ÃÄÄ docker-compose.yml
ÃÄÄ .env.example
ÃÄÄ LICENSE
ÃÄÄ SECURITY.md
ÃÄÄ CONTRIBUTING.md
ÃÄÄ CODE_OF_CONDUCT.md
ÀÄÄ README.md
```

---

## ?? Getting Started

> Development setup instructions. The commands and configuration below represent the intended development workflow and may change as the project evolves.

### Prerequisites

Make sure you have installed:

- Python 3.12+
- Node.js 20+
- Docker Engine or Docker Desktop
- Docker Compose
- Git

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cyberlab.git

cd cyberlab
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Example configuration:

```env
APP_NAME=CyberLab
APP_ENV=development
APP_DEBUG=true

DATABASE_URL=postgresql://cyberlab:cyberlab@db:5432/cyberlab

SECRET_KEY=change-this-development-secret
```

Never commit real credentials or production secrets.

### 3. Start the infrastructure

```bash
docker compose up --build
```

### 4. Access the services

| Service | Address |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

These endpoints are planned development defaults.

---

## ?? Laboratory Catalog

The initial release will focus on a curated collection of educational laboratories.

### Web Security

| Laboratory | Description | Difficulty |
|---|---|---|
| Web Starter | Introduction to web vulnerabilities | Beginner |
| SQL Injection Lab | Understand unsafe database queries | Intermediate |
| XSS Lab | Understand client-side injection | Intermediate |

### API Security

| Laboratory | Description | Difficulty |
|---|---|---|
| API Starter | API reconnaissance and security basics | Beginner |
| BOLA Lab | Broken Object Level Authorization | Intermediate |
| Auth Lab | Authentication and authorization weaknesses | Intermediate |

### Linux Security

| Laboratory | Description | Difficulty |
|---|---|---|
| Linux Starter | Linux permissions and security | Beginner |
| Privilege Lab | Understand privilege escalation risks | Advanced |
| Misconfiguration Lab | Identify insecure system configurations | Intermediate |

### Network Security

| Laboratory | Description | Difficulty |
|---|---|---|
| Network Starter | Networking fundamentals | Beginner |
| Service Discovery | Identify exposed laboratory services | Intermediate |
| Network Defense | Understand segmentation and monitoring | Advanced |

---

## ??? Development Roadmap

CyberLab will be developed incrementally, prioritizing a functional and secure core before expanding its laboratory ecosystem.

```mermaid
flowchart TD
    A["Phase 1: Foundation"]
    B["Phase 2: Core Backend"]
    C["Phase 3: Laboratory Engine"]
    D["Phase 4: Web Dashboard"]
    E["Phase 5: Challenge System"]
    F["Phase 6: Reporting"]
    G["Phase 7: Community Labs"]
    H["Phase 8: Advanced Features"]

    A --> B --> C --> D --> E --> F --> G --> H
```

### Phase 1 - Foundation

- [ ] Initialize repository.
- [ ] Define project architecture.
- [ ] Configure Docker development environment.
- [ ] Create backend structure.
- [ ] Create frontend structure.
- [ ] Configure PostgreSQL.
- [ ] Establish coding standards.

### Phase 2 - Backend Development

- [ ] Implement FastAPI application.
- [ ] Create database models.
- [ ] Implement authentication.
- [ ] Implement user management.
- [ ] Create laboratory API endpoints.
- [ ] Add automated tests.

### Phase 3 - Laboratory Engine

- [ ] Integrate Docker SDK.
- [ ] Implement laboratory creation.
- [ ] Implement start and stop operations.
- [ ] Implement laboratory isolation.
- [ ] Add resource restrictions.
- [ ] Implement automatic cleanup.
- [ ] Add container health monitoring.

### Phase 4 - Web Dashboard

- [ ] Develop dashboard interface.
- [ ] Implement authentication screens.
- [ ] Create laboratory catalog.
- [ ] Create laboratory details page.
- [ ] Add lifecycle controls.
- [ ] Add status indicators.

### Phase 5 - Challenge System

- [ ] Create challenge models.
- [ ] Implement difficulty levels.
- [ ] Implement flag validation.
- [ ] Create scoring system.
- [ ] Track user progress.
- [ ] Add achievements.

### Phase 6 - Security Reports

- [ ] Create report generation engine.
- [ ] Store laboratory evidence.
- [ ] Add severity classification.
- [ ] Generate PDF reports.
- [ ] Include remediation recommendations.

### Phase 7 - Community Labs

- [ ] Define laboratory template format.
- [ ] Create contribution guidelines.
- [ ] Implement laboratory validation.
- [ ] Add community submissions.
- [ ] Create curated laboratory catalog.

### Phase 8 - Advanced Features

- [ ] Learning paths.
- [ ] Team competitions.
- [ ] Advanced monitoring.
- [ ] MITRE ATT&CK references.
- [ ] Blue Team exercises.
- [ ] Additional cloud security scenarios.

---

## ?? Security Principles

CyberLab is an educational platform that intentionally deploys vulnerable systems. Consequently, security must be considered throughout the development lifecycle.

### Core Security Requirements

1. **Isolation by default:** Laboratories must run in controlled environments.
2. **Least privilege:** Containers must receive only the permissions they require.
3. **Resource restrictions:** CPU, memory, storage, and execution time must be limited.
4. **Controlled networking:** No unrestricted connectivity to external networks.
5. **Input validation:** Laboratory definitions must be validated before deployment.
6. **Secret protection:** Credentials and sensitive configuration must never be exposed.
7. **Lifecycle management:** Expired environments must be destroyed automatically.
8. **Audit logging:** Laboratory creation, access, and destruction must be recorded.

### Responsible Use

CyberLab is not designed to attack third-party systems, bypass authorization, or conduct unauthorized penetration testing.

All testing must take place within environments explicitly owned or authorized by the operator.

---

## ?? Contributing

CyberLab is an open-source project and welcomes contributions from developers, cybersecurity researchers, students, and educators.

You can contribute by:

- Reporting bugs.
- Suggesting new features.
- Developing laboratory scenarios.
- Improving documentation.
- Fixing vulnerabilities in the platform itself.
- Adding automated tests.
- Reviewing pull requests.

### Contribution Workflow

```mermaid
flowchart TD
    A["Fork Repository"]
    B["Create Feature Branch"]
    C["Develop Changes"]
    D["Run Tests"]
    E["Submit Pull Request"]
    F["Code Review"]
    G["Merge Changes"]

    A --> B --> C --> D --> E --> F --> G
```

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

---

## ?? Learning Resources

CyberLab's educational content will reference established cybersecurity resources.

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [Docker Documentation](https://docs.docker.com/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)

---

## ??? Project Vision

The long-term vision is to create an accessible, modular, and community-driven cybersecurity training ecosystem.

CyberLab aims to make practical cybersecurity education easier to access by combining vulnerable environments, guided exercises, laboratory automation, and security assessment tools in a single platform.

The project will evolve through community contributions, continuous improvements, and new educational scenarios.

---

## ?? License

CyberLab is distributed under the MIT License.

See the [LICENSE](LICENSE) file for more information.

---

## ????? Authors & Community

Created as an open-source initiative to support practical cybersecurity education and ethical hacking research.

**Maintainer:** Miguel Zamudio (ELANONIMOGG)

**GitHub:** ELANONIMOGG

**Repository:** https://github.com/ELANONIMOGG/CyberLab-Laboratorio-Vulnerable.git

Contributions, ideas, discussions, and feedback are welcome.

---

<p align="center">

### ??? CyberLab

**Learn cybersecurity by building, testing, and understanding.**

*Build. Attack. Learn. Defend.*

</p>
