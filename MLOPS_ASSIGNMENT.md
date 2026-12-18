# MLOps Assignment Overview

This repository demonstrates the branch-based workflow and MLOps components used for the major assignment.

## Branches

- `main` is the primary branch containing the assignment documentation and final, reviewed repository state.
- `dev` was the development branch used to add the machine-learning training and testing scripts and the continuous-integration workflow.
- `docker_cicd` was the deployment branch used to add the Flask application, Docker container configuration, and Kubernetes deployment manifest.

The changes from `dev` and `docker_cicd` were previously merged into `main` through pull requests. The repository has since been restored to its initial state so that the project can demonstrate the MLOps work in a clear, controlled history.

## Work Completed

The assignment work included:

1. **Machine-learning training**
   - Added `train.py` for training the model.
   - Recorded model-training behavior as part of the reproducible pipeline.

2. **Model testing**
   - Added `test.py` for validating the trained model.
   - Added automated execution of tests through continuous integration.

3. **Continuous integration**
   - Added a GitHub Actions workflow under `.github/workflows/ci.yml`.
   - Configured the workflow to install dependencies and run the project checks.

4. **Application deployment**
   - Added `app.py` as a Flask application entry point.
   - Added `templates/index.html` and static assets for the web interface.

5. **Containerization**
   - Added `Dockerfile` to package the application and its dependencies into a container image.
   - Added Python dependencies in `requirements.txt`.

6. **Kubernetes deployment**
   - Added `k8_deployment.yaml` for deploying the containerized application to Kubernetes.

## Repository Purpose

The repository is intended to show an end-to-end MLOps assignment workflow, from model training and testing through CI, containerization, and Kubernetes deployment.
