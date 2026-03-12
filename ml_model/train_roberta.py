import pandas as pd
from datasets import load_dataset, Dataset
from transformers import RobertaTokenizerFast, RobertaForSequenceClassification, TrainingArguments, Trainer, \
    DataCollatorWithPadding

# Load local dataset
df = pd.read_csv("dataset/labeled_data.csv")

# Convert to binary labels, 1=hate 0=no hate
df["labels"] = (df["class"] == 0).astype(int)

# Only keep needed columns
df = df[["tweet", "labels"]]
df = df.rename(columns={"tweet": "text"})

# Reduce dataset size to speed up training process
df = df.sample(n=7000, random_state=42)

# convert to HuggingFace dataset
dataset = Dataset.from_pandas(df)

# Create train/validation split
dataset = dataset.train_test_split(test_size=0.2)

# Load tokenizer
tokenizer = RobertaTokenizerFast.from_pretrained("roberta-base")

data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

# preprocessing function for the datset
def preprocess(batch):
    # To speed up trainig process, sentences are cut off after 128 tokens. For this dataset this shouldn't be a problem
    return tokenizer(batch["text"], truncation=True, max_length=128)

# Apply the preprocess function to the dataset
dataset = dataset.map(preprocess, batched=True)

# Remove raw text column so Trainer gets only tensors
dataset = dataset.remove_columns("text")

# Load base model
model = RobertaForSequenceClassification.from_pretrained("roberta-base", num_labels=2)

# Training setup arguments
training_args = TrainingArguments(
    output_dir="./trained-roberta",
    num_train_epochs=3, # See dataset once
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    learning_rate=2e-5,
    weight_decay=0.01,
    eval_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
)

# Create trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset["train"],
    eval_dataset=dataset["test"], # Using test split as validation
    data_collator=data_collator,
)

# Train and save model
trainer.train()
trainer.save_model("./trained-roberta")
tokenizer.save_pretrained("./trained-roberta")
print("Training complete and model saved!")