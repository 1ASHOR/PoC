from datasets import load_dataset
from transformers import RobertaTokenizer, RobertaForSequenceClassification, TrainingArguments, Trainer

# Load dataset
dataset = load_dataset("nikesh66/Hatespeech-Dataset")

# Load tokenizer
tokenizer = RobertaTokenizer.from_pretrained("roberta-base")

# preprocessing function for the datset
def preprocess(batch):
    return tokenizer(batch["tweet"], padding="max_length", truncation=True)

# Apply the preprocess function to the dataset
dataset = dataset.map(preprocess, batched=True)

# Load base model
model = RobertaForSequenceClassification.from_pretrained("roberta-base", num_labels=2)

# Training setup arguments
training_args = TrainingArguments(
    output_dir="./trained-roberta",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    evaluation_strategy="epoch",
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
trainer.save_model("./trained-roberta")
tokenizer.save_pretrained("./trained-roberta")
print("Training complete and model saved!")