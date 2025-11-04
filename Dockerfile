FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Download NLTK data
RUN python -c "import nltk; \
    nltk.download('wordnet', download_dir='./nltk_data'); \
    nltk.download('averaged_perceptron_tagger', download_dir='./nltk_data'); \
    nltk.download('punkt', download_dir='./nltk_data'); \
    nltk.download('stopwords', download_dir='./nltk_data')"

# Set environment variable for port
ENV PORT 8080

# Run the application
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 main:app