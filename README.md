# HawkBot - Discord Activity Tracker

HawkBot is a **Discord bot** built with `discord.py` and `Django` that tracks **user activity** on a Discord server.\
It records when users **join/leave voice channels** and **send messages** in text channels, storing this data in a **PostgreSQL database** for further analysis.

## 📌 Features

👉 **Track Voice Activity**: Logs when users join, leave, or switch voice channels.\
👉 **Track Message Activity**: Stores user messages in text channels.\
👉 **Server & Channel Registration**: Automatically detects and registers Discord servers and channels.\
👉 **Scalable Database**: Uses PostgreSQL for structured and efficient data storage.

---

## 🛠️ Installation

### 1️⃣ Prerequisites

- Python `3.10+`
- PostgreSQL (or another supported database)
- A **Discord bot token**

### 2️⃣ Clone the Repository

```bash
git clone https://github.com/alerodrom/hawkbot.git
cd hawkbot
```

### 3️⃣ Set Up a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Configure the Database

Edit the `settings.py` file and update the database configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'hawkbot_db',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Run database migrations:

```bash
python manage.py migrate
```

### 6️⃣ Set Up Environment Variables

Create a `.env` file and add your **Discord bot token**:

```
DISCORD_BOT_TOKEN=your_token_here
```

---

## 🚀 Running the Bot

Once everything is set up, start the bot with:

```bash
python run_bot.py
```

---

## 🛠️ Configuration

### Enabling Bot Intents

Go to the [Discord Developer Portal](https://discord.com/developers/applications):

1. Select your bot.
2. Navigate to **Bot → Privileged Gateway Intents**.
3. Enable **"Message Content Intent"** and **"Server Members Intent"**.

### Adjusting Logging

Modify the logging settings in `settings.py` to track events more effectively:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': 'bot.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
```

---

## 🏰️ Roadmap

👉 Add an admin panel for viewing user activity.\
👉 Implement data export for analytics.\
👉 Add a real-time dashboard with **Django Channels**.\
👉 Integrate **Redis** for caching.

---

## 🤝 Contributing

1. **Fork** the repository.
2. Create a **new branch** (`feature/your-feature`).
3. Commit your changes and **push**.
4. Submit a **Pull Request**.

---

## 🐝 License

This project is licensed under the **MIT License**.

---

## 📱 Contact

For support or inquiries, contact:\
Alejandro Rodríguez · [alerodrom.es](https://alerodrom.es)

```
```
