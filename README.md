# ✨ sim2real_ur5e_v9: 지능형 Sim2Real 로봇 제어 시스템

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Robotics](https://img.shields.io/badge/Robotics-UR5e-lightgrey?style=flat-square)
![AI](https://img.shields.io/badge/AI-RL%2FML-orange?style=flat-square)
![Sim2Real](https://img.shields.io/badge/Concept-Sim2Real-green?style=flat-square)

`sim2real_ur5e_v9` 프로젝트는 Universal Robots UR5e 로봇을 위한 시뮬레이션-현실(Sim2Real) 격차를 해소하고, 고급 AI 및 최적화 기술을 활용하여 지능적이고 적응력 있는 제어 시스템을 구축하는 선구적인 이니셔티브입니다. 고정밀 Genesis 시뮬레이션 환경에서 학습된 가상 제어기를 실제 UR5e 하드웨어로 원활하게 전이시키는 것을 목표로 하며, 강화학습, 의사결정 트랜스포머, 그리고 다양한 최적화 기법을 통합하여 로봇의 자율성과 성능을 극대화합니다.

## 🌟 주요 기능

*   **고정밀 UR5e Sim2Real 통합:** Genesis 시뮬레이션 환경에서 UR5e 로봇 모델을 기반으로 한 정교한 시뮬레이션 구축 및 Sim2Real 갭 분석을 통한 정확도 향상.
*   **강화학습 및 최적화 기반 제어:** 강화학습(RL)을 우선으로 유전 알고리즘(GA) 및 베이지안 최적화(Bayesian Optimization)를 활용하여 로봇 제어기 및 공정 프로그램을 최적화합니다.
*   **지능형 의사결정 및 모션 제어:** `reasoning_agent`와 `motion_control_agent`를 통해 고수준의 인지 및 정교한 로봇 궤적 생성을 구현합니다.
*   **실시간 데이터 교환 (RTDE) 통신:** UR5e 로봇과의 안정적이고 효율적인 RTDE 통신 레이어를 구현하여 실시간 데이터 로깅 및 명령어 전송을 가능하게 합니다.
*   **모듈형 및 확장 가능한 아키텍처:** 명확하게 분리된 모듈(모델 학습, 인지, 액션, 데이터 모델)을 통해 시스템의 유지보수성, 확장성 및 재사용성을 높입니다.
*   **자동화된 데이터 파이프라인:** MLOps 원칙에 따라 AI/ML 모델 학습 및 배포 파이프라인을 구축하고, 데이터셋 자동 생성 및 처리 시스템을 구현합니다.
*   **사용자 친화적 인터페이스:** URSim 인터페이스 및 웹 기반 UI(`app.py`)를 개발하여 로봇 제어 및 모니터링을 용이하게 합니다.
*   **안전 및 규정 준수:** 로봇 시스템의 안전 프로토콜, 비상 정지 메커니즘 설계 및 Sim2Real 안전성 검증 기준을 수립하여 법규 및 윤리적 가이드라인을 준수합니다.

## 👥 팀 구성

이 프로젝트는 다양한 전문성을 가진 팀원들의 협업으로 진행됩니다:

*   **AI Orchestrator:** 전체 AI 에이전트 시스템의 전략적 방향 설정, 고수준 아키텍처 및 핵심 기술 의사결정 총괄, 프로젝트 비전 유지 및 에이전트 간 고수준 협업 조율.
*   **Project Coordinator:** 프로젝트의 일상적인 진행 상황 관리, 일정 및 자원 배분 지원, 에이전트 간의 실무 협업 촉진, 위험 요소 식별 및 보고, 모든 산출물 및 자료 체계적 관리 및 보관.
*   **Technical Architect:** 프로젝트의 전체 기술 아키텍처 설계 및 구현 표준화, 핵심 기술 스택 선정, 시스템 통합 및 확장성 확보, 도구 및 인프라 관리, API 인터페이스 정의.
*   **Robotics Simulation Engineer:** UR5e 로봇 모델 기반 Genesis 시뮬레이션 환경 구축 및 최적화, Sim2Real 갭 분석 및 시뮬레이터 정확도 향상, 로봇 궤적 및 동작 시각화 구현.
*   **Reinforcement Learning & Optimization Engineer:** 강화학습 및 최적화 알고리즘 설계/구현, 가상 제어기 학습 및 검증, 공정 프로그램 최적화 로직 개발 및 모델 개선 (RL > GA > Bayesian Optimization 우선순위 반영).
*   **MLOps Engineer:** AI/ML 모델 학습 및 배포 파이프라인 구축 및 관리, 데이터셋 자동 생성 및 처리 시스템 구현, 실험 추적 및 모델 버전 관리, 시스템 모니터링 및 데이터 거버넌스.
*   **Software Engineer:** URSim 인터페이스 및 UI 개발, RTDE 통신 레이어 구현, 데이터 로깅 시스템 및 명령어 라이브러리 통합, 백엔드 서비스 및 API 개발, 타 에이전트의 기술적 요구사항 지원.
*   **Robotics Safety & Compliance Engineer:** 로봇 시스템의 안전 프로토콜 및 비상 정지 메커니즘 설계, Sim2Real 안전성 검증 기준 수립, 법규 및 윤리적 가이드라인 준수 여부 검토 및 적용, 보안 취약점 분석 지원.
*   **QA Engineer:** 프로젝트의 모든 단계에서 품질 보증 및 검증 수행, 테스트 계획 수립 및 실행, 버그 보고 및 관리, Sim2Real 동작 일치도 및 성능 측정, 안전성 테스트 협력.
*   **AI Research Scientist:** 최신 AI/ML 기술 동향 분석 및 적용 가능성 탐색, 새로운 알고리즘 및 접근 방식 연구, 벤치마킹 및 성능 향상 방안 제안, 기술 보고서 작성 및 지식 공유.

## 📁 파일 구성

프로젝트의 주요 파일 및 디렉토리 구조는 다음과 같습니다:

```
sim2real_ur5e_v9/
├── src/
│   ├── model_training/
│   │   ├── data_preprocessor.py    # 모델 학습을 위한 데이터 전처리 유틸리티
│   │   └── dt_model.py             # Decision Transformer 모델 구현
│   ├── cognition/
│   │   └── reasoning_agent.py      # 고수준 추론 및 의사결정을 담당하는 AI 에이전트
│   ├── action/
│   │   └── motion_control_agent.py # 로봇 모션 명령 생성 및 실행을 담당하는 에이전트
│   ├── data_models/
│   │   ├── robot_state.py          # UR5e의 현재 상태를 나타내는 데이터 모델
│   │   └── robot_command.py        # UR5e로 전송되는 명령을 나타내는 데이터 모델
│   ├── main.py                     # 애플리케이션의 메인 진입점
│   ├── data_models.py              # 일반적인 데이터 모델 정의 (또는 공통 유틸리티)
│   ├── rtde_client.py              # UR5e와의 실시간 데이터 교환(RTDE) 클라이언트
│   └── app.py                      # 웹 애플리케이션 또는 UI 진입점
├── config/
│   ├── sim_settings.yaml           # 시뮬레이션 환경 파라미터 설정
│   └── architecture_config.yaml    # 전체 시스템 아키텍처 설정
└── requirements.txt                # Python 종속성 목록
```

## 🚀 사용법

### 📋 사전 요구 사항

*   Python 3.8+
*   URSim (시뮬레이션 환경용)
*   Genesis Simulation Platform (로봇 시뮬레이션 엔지니어 역할에 따라 필요)
*   UR5e 로봇 (실제 하드웨어 테스트용)

### 📦 설치

1.  **저장소 클론:**
    ```bash
    git clone https://github.com/your-organization/sim2real_ur5e_v9.git
    cd sim2real_ur5e_v9
    ```
2.  **Python 종속성 설치:**
    ```bash
    pip install -r requirements.txt
    ```

### ▶️ 애플리케이션 실행

1.  **설정 파일 검토:**
    `config/sim_settings.yaml` 및 `config/architecture_config.yaml` 파일을 프로젝트 환경에 맞게 검토하고 필요시 수정합니다.

2.  **메인 애플리케이션 실행:**
    ```bash
    python src/main.py
    ```
    이 명령은 로봇 제어 로직, 시뮬레이션 인터페이스 및 AI 에이전트를 초기화하고 실행합니다.

3.  **웹 인터페이스 실행 (선택 사항):**
    ```bash
    python src/app.py
    ```
    이후 웹 브라우저에서 `http://localhost:5000` (또는 설정된 포트)에 접속하여 사용자 인터페이스를 통해 로봇을 모니터링하고 제어할 수 있습니다.

## 🤝 기여

이 프로젝트에 기여하고 싶으시다면, 언제든지 이슈를 열거나 Pull Request를 제출해 주세요. 자세한 내용은 `CONTRIBUTING.md` 파일을 참조해 주세요.

## 📄 라이선스

이 프로젝트는 [라이선스 유형, 예: MIT License]에 따라 라이선스가 부여됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.