# 📊 SentimentBook

A simple **real-time sentiment analysis text editor** built from scratch using Python.

This project combines a custom-built sentiment model with a GUI to visualize emotions in text as you type.

---

## 🚀 Features

* 🧠 Custom sentiment analysis model (no external ML libraries)
* ✍️ Real-time text analysis while typing
* 🎨 Dynamic background color:

  * Green → Positive
  * Grey → Neutral
  * Red → Negative
* 📂 Basic text editor (open, save, new files)
* ⚡ Uses log probabilities for numerical stability

---

## 🧠 How It Works

This project implements a simplified version of a **Naive Bayes classifier**:

1. Load dataset (`train.csv`)
2. Split into:

   * Positive
   * Neutral
   * Negative
3. Count word frequencies per class
4. Convert counts → probabilities
5. Compute class probabilities for new text:

Instead of multiplying small probabilities:

* We use **log probabilities** to avoid underflow

```
log(P(class)) + Σ log(P(word | class))
```

Then we convert back to normal probabilities for visualization.

---

## 🎨 Visualization

The editor background changes color based on sentiment:

| Sentiment | Color |
| --------- | ----- |
| Positive  | Green |
| Neutral   | Grey  |
| Negative  | Red   |

The color is a weighted mix of probabilities.

---

## 📁 Project Structure

```
SentimentBook/
│── main.py        # Sentiment model
│── app.py         # GUI application
│── train.csv      # Dataset (not included in repo ideally)
│── notebook.ipynb # Explanation & experiments
│── README.md
```

---

## 📦 Dataset

Dataset used:

* Sentiment Analysis Dataset from Kaggle
  https://www.kaggle.com/datasets/abhi8923shriv/sentiment-analysis-dataset

⚠️ Note: Due to size, `train.csv` is not included. Download it manually.

---

## ▶️ How to Run

### 1. Clone the repo

```bash
git clone https://github.com/Relizu/SentimentBook.git
cd SentimentBook
```

### 2. Install dependencies

```bash
pip install pandas
```

### 3. Run the app

```bash
python app.py
```

---

## 🧪 Example

Start typing something like:

```
I love this project it is amazing
```

→ Background becomes **green**

```
This is terrible and I hate it
```

→ Background becomes **red**

---

## 🛠️ Tech Stack

* Python
* Pandas
* Tkinter (GUI)

---

## 💡 Future Improvements

* 🔤 Add Arabic sentiment support
* 🤖 Replace with deep learning model
* 🧹 Better text preprocessing (stemming, stopwords)
* 💾 Save/load trained model
* 🌐 Deploy as web app

---

## 👤 Author

GitHub: https://github.com/Relizu

---

## ⭐ Notes

This project was built for learning purposes:

* Understanding NLP fundamentals
* Implementing ML from scratch
* Combining ML with UI

---

## 📌 Why This Project Matters

Instead of using ready-made libraries, this project shows:

* You understand **how models actually work**
* You can build **end-to-end applications**
* You can connect **AI + UI**

---
