import argparse
import re
from pathlib import Path

from wordcloud import WordCloud

DEFAULT_TEXT = """Natural language processing helps machines understand human language with remarkable accuracy.
It combines linguistics, machine learning, and data science to analyze text, speech, and sentiment.
NLP systems can summarize documents, detect topics, classify messages, and answer questions.
Word clouds are a simple visual summary that highlight the most frequent words in text.
They are useful in exploring themes, reviewing documents, and presenting insights in a compact form.
"""

COMMON_STOPWORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are", "as",
    "at", "be", "because", "been", "before", "being", "below", "between", "both", "but", "by", "can",
    "did", "do", "does", "doing", "down", "during", "each", "few", "for", "from", "further", "had",
    "has", "have", "having", "he", "her", "here", "hers", "herself", "him", "himself", "his", "how",
    "i", "if", "in", "into", "is", "it", "its", "itself", "just", "me", "more", "most", "my", "myself",
    "no", "nor", "not", "of", "off", "on", "once", "only", "or", "other", "our", "ours", "ourselves",
    "out", "over", "own", "s", "same", "she", "should", "so", "some", "such", "t", "than", "that",
    "the", "their", "theirs", "them", "themselves", "then", "there", "these", "they", "this", "those",
    "through", "to", "too", "under", "until", "up", "very", "was", "we", "were", "what", "when", "where",
    "which", "while", "who", "whom", "why", "will", "with", "you", "your", "yours", "yourself",
    "yourselves"
}


def tokenize_and_clean(text: str) -> str:
    text = text.lower()
    tokens = re.findall(r"[a-z]+(?:'[a-z]+)?", text)
    cleaned_tokens = [token for token in tokens if token not in COMMON_STOPWORDS]
    return " ".join(cleaned_tokens)


def generate_wordcloud(text: str, output_path: str, width: int = 1200, height: int = 800, max_words: int = 50):
    if not text or not text.strip():
        raise ValueError("Input text is empty. Please provide some text or a file with text.")

    cleaned_text = tokenize_and_clean(text)
    if not cleaned_text.strip():
        raise ValueError("After cleaning, no words remain. Try a different input text.")

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    wordcloud = WordCloud(
        width=width,
        height=height,
        background_color="white",
        max_words=max_words,
        colormap="viridis",
        contour_width=1,
        contour_color="steelblue",
    ).generate(cleaned_text)

    wordcloud.to_file(str(output_file))
    print(f"Word cloud saved to: {output_file.resolve()}")


def main():
    parser = argparse.ArgumentParser(description="Generate a word cloud from text input.")
    parser.add_argument("--input", type=str, help="Path to a text file to process.")
    parser.add_argument("--text", type=str, help="Raw text to generate the word cloud from.")
    parser.add_argument("--output", type=str, default="wordcloud_output\wordcloud.png", help="Output image path.")
    parser.add_argument("--width", type=int, default=1200, help="Word cloud image width in pixels.")
    parser.add_argument("--height", type=int, default=800, help="Word cloud image height in pixels.")
    parser.add_argument("--max-words", type=int, default=50, help="Maximum words to display in the cloud.")
    args = parser.parse_args()

    if args.input:
        text = Path(args.input).read_text(encoding="utf-8")
    elif args.text:
        text = args.text
    else:
        text = DEFAULT_TEXT

    generate_wordcloud(text, args.output, width=args.width, height=args.height, max_words=args.max_words)


if __name__ == "__main__":
    main()
