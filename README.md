# CancerCompanion

CancerCompanion is a mobile health platform designed to support early cancer symptom reporting, clinical review, and treatment journey tracking for patients in Ghana and similar low-resource settings.

The platform focuses on bridging the gap between early symptom recognition and timely access to professional cancer care, while also providing emotional, logistical, and social support throughout the treatment journey.

---

## Problem Statement

Cancer remains one of the most under-discussed and late-detected health conditions in many parts of Africa, including Ghana.  
Many individuals experience cancer-related symptoms for months but delay seeking medical attention due to:

- Low awareness of early cancer symptoms  
- Fear, stigma, and misinformation  
- Difficulty accessing specialist care (oncologists)  
- Poor coordination between patients, doctors, and caregivers  

As a result, a large percentage of cancer cases are diagnosed at advanced stages, leading to complex treatment, emotional distress, financial strain, and disruption to education and daily life.

---

## The Solution

CancerCompanion provides a digital support system that helps patients take early action and stay supported throughout their cancer care journey.

At a high level, the platform enables users to:

- Log early symptoms and severity
- Have symptoms reviewed by healthcare practitioners
- Receive referrals to oncologists when further evaluation is needed
- Track confirmed cancer treatments (e.g. chemotherapy, surgery, radiation)
- Receive reminders for treatments and follow-ups
- Stay emotionally supported through notifications and chatbot messaging
- Involve caregivers in the care process

The platform does **not diagnose cancer**. Instead, it supports timely action, informed decision-making, and continuous care coordination.

---

## Target Users

- Patients experiencing suspected or confirmed cancer symptoms  
- Young adults and students undergoing cancer treatment  
- Doctors and healthcare practitioners involved in cancer care  
- Caregivers supporting patients during treatment  

---

## Current Project Status

This repository contains the **early backend foundation** of CancerCompanion.

Current focus:
- Data models and system design
- Core medical entities (patients, doctors, symptoms, treatments)
- Clean, scalable architecture for future development

Development is currently paused due to an internship commitment, with plans to resume and expand the project.

---

## Implemented Core Models

The backend currently includes the following core models:

- **Patient** – stores patient account information  
- **Doctor** – stores healthcare practitioner profiles  
- **SymptomLog** – captures patient-reported symptoms and severity  
- **TreatmentPlan** – represents a confirmed cancer treatment journey  
- **TreatmentEvent** – individual treatment sessions or appointments  
- **Notification** – reminders and system messages  
- **Caregiver** – trusted individuals supporting the patient  

Relationships and advanced logic will be introduced in later phases.

---

## Technology Stack

- Python  
- SQLAlchemy (ORM)  
- PostgreSQL  
- Async backend architecture  



## Vision

CancerCompanion aims to become a trusted digital companion for cancer patients, helping reduce late detection, improve care coordination, and ensure that no patient feels alone throughout their treatment journey.

The long-term vision is to scale across Africa and other regions facing similar challenges in cancer awareness and access to care.

---
