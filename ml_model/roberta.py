import os
import torch
from datasets import load_dataset
from transformers import RobertaTokenizer, RobertaForSequenceClassification, TrainingArguments, Trainer


class Roberta:
    def __init__(self, model_dir= os.path.join(os.path.dirname(__file__), "trained-roberta")):
        self.model_dir = model_dir
        self.model = None
        self.tokenizer = None


    def train_model(self):
        print("Training the Roberta model")
        # Load dataset
        dataset = load_dataset("hate_speech18")

        # Load tokenizer
        tokenizer = RobertaTokenizer.from_pretrained("roberta-base")

        # preprocessing function for the datset
        def preprocess(batch):
            return tokenizer(batch["text"], padding="max_length", truncation=True)

        # Apply the preprocess function to the dataset
        dataset = dataset.map(preprocess, batched=True)

        # Load base model
        model = RobertaForSequenceClassification.from_pretrained("roberta-base", num_labels=2)

        # Training setup arguments
        training_args = TrainingArguments(
            output_dir=self.model_dir,
            num_train_epochs=3,
            per_device_train_batch_size=8,
        )

        # Create trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=dataset["train"],
            eval_dataset=dataset["validation"],
        )

        # Train and save model
        trainer.train()
        trainer.save_model(self.model_dir)
        tokenizer.save_pretrained(self.model_dir)
        print("Training complete and model saved!")


    # Load model
    def load_model(self):
        # If model directory does not exist, train model
        if not os.path.exists(self.model_dir):
            raise Exception("Trained model doesn't exist!")

        # Load model & tokenizer
        self.model = RobertaForSequenceClassification.from_pretrained(self.model_dir)
        self.tokenizer = RobertaTokenizer.from_pretrained(self.model_dir)
        # Switch to evaluation mode || Turn off training behavior
        self.model.eval()


    # Prediction function
    def predict(self, text):
        if self.model is None or self.tokenizer is None:
            self.load_model()

        input = self.tokenizer(text, return_tensors="pt")
        with torch.no_grad():
            output = self.model(**input)

        probs = torch.softmax(output.logits, dim=1)
        hate_probability = float(probs[0][1])
        return hate_probability