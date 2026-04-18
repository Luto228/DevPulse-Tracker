# DevPulse Tracker
**A personal productivity dashboard for developers via Telegram.**

DevPulse Tracker is an asynchronous Telegram bot designed to help developers track project milestones, monitor GitHub activity, and maintain a consistent coding discipline.

## 🚀 Current Functionality

The bot is currently in early development. The following features are live:
*   **User Recognition**: Personal greeting based on Telegram username or first name.
*   **ID Retrieval**: Quick command to find your Telegram User ID.
*   **Secure Token Management**: Owner-only access to bot credentials via Telegram.

> [!NOTE]
> This project is growing rapidly. Many more advanced features like GitHub sync, milestone tracking, and automated reminders are in the development pipeline.

## 🕹 Core Commands

*   `/start` — Initialize the bot and receive a personalized greeting.
*   `/MyId` — Get your unique Telegram User ID (useful for configuration).
*   `/GiveToken` — (Owner only) Retrieve the bot's token directly in the chat.

## 🛠 Tech Stack

*   **Core**: Python 3.10+
*   **Framework**: [aiogram 3.x](https://github.com/aiogram/aiogram) (Asynchronous Telegram Bot API)
*   **Database**: SQLite3 (Planned)
*   **Networking**: `aiohttp` for asynchronous requests

## 📦 Installation & Setup

To get the bot running, follow these steps:

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/Luto228/DevPulse-Tracker.git
    cd DevPulse-Tracker
    ```

2.  **Set Up a Virtual Environment**:
    ```bash
    python -m venv .venv
    # On Windows:
    .venv\Scripts\activate
    # On macOS/Linux:
    source .venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install aiogram
    ```

4.  **Configure the Bot**:
    *   Locate the `config.py.example` file in the root directory.
    *   Rename it to `config.py` (remove the `.example` extension).
    *   Open `config.py` and replace the placeholders:
        *   `TOKEN`: Your Telegram Bot Token from [@BotFather](https://t.me/BotFather).
        *   `OWNERID`: Your Telegram User ID (use `/MyId` if you don't know it).

5.  **Run the Bot**:
    ```bash
    python bot.py
    ```

## 🗺 Roadmap

- [ ] **GitHub Streak Sync**: Automated contribution tracking.
- [ ] **Milestone Management**: CRUD operations for project goals.
- [ ] **Advanced Analytics**: Visualized productivity charts.
- [ ] **Multi-user Support**: Team-based tracking features.

---
*Professional development tool in active expansion.*
