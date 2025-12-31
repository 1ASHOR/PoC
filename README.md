# HateSpeech Detector Proof of Concept

## Overview
This is a **Proof of Concept (PoC)** for a hatespeech detection system. The project demonstrates the use of **pipeline design patterns** in machine learning applications and implements the **RoBERTa** model for text classification. 

The model is trained on the **Davidson et al. – Hate Speech and Offensive Language Dataset** and can classify user input text as either hateful or not hateful.

---

## Features
- ML pipeline implementation using RoBERTa.
- RoBERTa training script with **Davidson et al. – Hate Speech and Offensive Language Dataset**.
- Simple text input for checking hatespeech.
- GUI application for user input (feedback-based improvement).

---

## Usage
1. **Clone or fork the repository**:
    ```bash
    git clone https://github.com/1ASHOR/PoC
    ```

2. **Navigate into the project folder
    ```bash
    cd PoC
    ```

3. **Train the RoBERTa model** (approx. 20 minutes):
    ```bash
    python train_roberta.py
    ```

4. **Run the main application** to check text input:
    ```bash
    python main.py
    ```

5. **Interact with the GUI** to input text and see if it is classified as hate speech.

---

## Feedback
During the PoC development, the following feedback was received:

- ✅ **Implemented**: Added a GUI application to input text.
- ❌ **Not implemented (PoC limitations)**:
  - Model output not yet shown on the GUI.
  - Labels are currently simple `Hate / No Hate`; more explicit labels could improve usability.
  - Model training could be optimized (currently ~20 minutes).
  - Accuracy could be improved with further tuning.

These features may be considered for future development, but are not included in this PoC.

---

## License
This project is licensed under the **MIT License**.  

