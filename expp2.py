import tensorflow as tf
from transformers import AutoTokenizer, TFAutoModelForSequenceClassification

# Load pre-trained BERT model and tokenizer
model_name = "bert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = TFAutoModelForSequenceClassification.from_pretrained(
    model_name, num_labels=2
)

# Input text for sentiment analysis
text = "The movie was very interesting and enjoyable."

# Tokenize input text
inputs = tokenizer(
    text,
    return_tensors="tf",
    padding=True,
    truncation=True,
    max_length=128
)

# Perform inference
outputs = model(inputs)
logits = outputs.logits

# Apply softmax to get probabilities
probabilities = tf.nn.softmax(logits, axis=1)

# Get predicted class
predicted_class = tf.argmax(probabilities, axis=1).numpy()[0]

# Display result
if predicted_class == 1:
    print("Sentiment: Positive")
else:
    print("Sentiment: Negative")
