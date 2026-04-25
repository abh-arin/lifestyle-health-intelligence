# Lifestyle Health Intelligence System

## Overview

This project presents a machine learning-based system designed to analyze lifestyle parameters and predict health risk levels. The system considers factors such as sleep duration, stress level, physical activity, heart rate, and daily steps to provide meaningful insights into an individual's overall health condition.

## Features

* Predicts health risk categories: Healthy, At Risk, and Critical
* Real-time prediction using a Streamlit web application
* Data preprocessing and feature engineering
* User-friendly interface for input and result visualization
* Provides recommendations based on predicted risk

## Technologies Used

* Python
* Pandas and NumPy for data processing
* Scikit-learn for machine learning (Decision Tree model)
* Streamlit for web application development
* Matplotlib for data visualization

## Model Description

The system uses a Decision Tree classifier to categorize health risk levels. The model is trained on structured lifestyle data and evaluates multiple input features simultaneously to produce accurate and interpretable predictions.

## Project Structure

app.py                # Streamlit application
model.pkl             # Trained machine learning model
dataset.csv           # Dataset used for training
requirements.txt      # Project dependencies
notebook.ipynb        # Development and experimentation notebook

## Installation and Setup

1. Clone the repository:
   git clone https://github.com/abh-arin/lifestyle-health-intelligence.git
   cd lifestyle-health-intelligence

2. Install dependencies:
   pip install -r requirements.txt

3. Run the application:
   streamlit run app.py

## Live Demo

[View Live Application](https://lifestyle-health-intelligence.streamlit.app/)

## Usage

Enter lifestyle parameters such as sleep duration, stress level, physical activity, heart rate, and daily steps through the web interface. The system will predict the corresponding health risk level and display the result.

## Future Enhancements

* Improve model performance using advanced machine learning algorithms
* Integrate additional health-related features
* Enhance user interface and visualization
* Deploy with database integration for persistent storage
