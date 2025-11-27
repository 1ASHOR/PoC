from datasets import load_dataset
from transformers import RobertaTokenizer, RobertaForSequenceClassification, TrainingArguments, Trainer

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

# Training setup
training_args = TrainingArguments(
    output_dir="roberta-base", #should be renamed
    num_train_epochs=3,
    per_device_train_batch_size=8,
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset["train"],
    eval_dataset=dataset["validation"],
)

# Train
trainer.train()

# Save model and tokenizer to reload later
trainer.save_model("roberta-base")
tokenizer.save_pretrained("roberta-base") #should be renamed to output dir