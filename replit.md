# Replicate API Demo

## Overview
This is a simple Python application that demonstrates how to use the Replicate API to run machine learning models. The current example uses Stability AI's SDXL model to generate images from text prompts.

## Project Setup
- **Language**: Python 3.11
- **Dependencies**: replicate (v1.0.7)
- **API**: Replicate API (requires REPLICATE_API_TOKEN)

## Recent Changes
- **October 26, 2025**: Initial import and setup for Replit environment
  - Installed Python 3.11 and replicate library
  - Fixed incomplete model reference in main.py
  - Configured REPLICATE_API_TOKEN secret
  - Set up workflow to run the application

## Configuration
The application requires a `REPLICATE_API_TOKEN` environment variable, which is stored securely in Replit Secrets.

## How It Works
The script:
1. Loads the Replicate API token from environment variables
2. Creates a Replicate client
3. Runs the SDXL model with a text prompt
4. Returns image output as FileOutput objects

## Running the Application
The application runs automatically via the "Run" workflow, which executes `python main.py`.

## Model Information
Currently using: `stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b`

This model generates images from text descriptions.
