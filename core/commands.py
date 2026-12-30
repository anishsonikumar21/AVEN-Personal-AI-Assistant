import webbrowser
import subprocess
import os
import re
from urllib.parse import quote
from datetime import datetime


def find_installed_app(command):

    remove_words = [
        "open", "khol", "kholo", "kholna",
        "launch", "start", "run", "please",
        "mujhe", "mera", "meri", "aven", "hey aven"
    ]

    app_name = command.lower().strip()

    for word in remove_words:
        app_name = app_name.replace(word, " ")

    app_name = re.sub(r"\s+", " ", app_name).strip()

    if not app_name:
        return None

    if "whatsapp" in app_name:
        return None

    start_menu_locations = [
        os.path.expandvars(
            r"%APPDATA%\Microsoft\Windows\Start Menu\Programs"
        ),
        os.path.expandvars(
            r"%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs"
        )
    ]

    for folder in start_menu_locations:

        if not os.path.exists(folder):
            continue

        for root, dirs, files in os.walk(folder):

            for file in files:

                if not file.lower().endswith((".lnk", ".url")):
                    continue

                shortcut_name = os.path.splitext(file)[0].lower()

                if app_name == shortcut_name:

                    shortcut_path = os.path.join(root, file)

                    try:
                        os.startfile(shortcut_path)
                        return shortcut_name.title()
                    except:
                        pass

                if app_name in shortcut_name:

                    shortcut_path = os.path.join(root, file)

                    try:
                        os.startfile(shortcut_path)
                        return shortcut_name.title()
                    except:
                        pass

    return None


def execute_command(command):

    command = command.lower().strip()

    # ==========================================
    # YOUTUBE SEARCH
    # ==========================================

    youtube_match = re.search(
        r"youtube\s+(?:par|pe|per|me|mein)\s+(.+?)\s+search\s+kar(?:o)?$",
        command
    )

    if youtube_match:

        search_query = youtube_match.group(1).strip()

        if search_query:

            youtube_url = (
                "https://www.youtube.com/results?search_query="
                + quote(search_query)
            )

            webbrowser.open(youtube_url)

            return f"YouTube par {search_query} search kar diya Boss."

    # ==========================================
    # GOOGLE SEARCH
    # ==========================================

    google_match = re.search(
        r"google\s+(?:par|pe|per|me|mein)\s+(.+?)\s+search\s+kar(?:o)?$",
        command
    )

    if google_match:

        search_query = google_match.group(1).strip()

        if search_query:

            google_url = (
                "https://www.google.com/search?q="
                + quote(search_query)
            )

            webbrowser.open(google_url)

            return f"Google par {search_query} search kar diya Boss."

    # ==========================================
    # GENERAL SEARCH
    # ==========================================

    general_search = re.search(
        r"^(.+?)\s+search\s+kar(?:o)?$",
        command
    )

    if general_search:

        search_query = general_search.group(1).strip()

        # Don't treat website-opening commands as searches
        if search_query not in [
            "google",
            "youtube",
            "github",
            "instagram"
        ]:

            google_url = (
                "https://www.google.com/search?q="
                + quote(search_query)
            )

            webbrowser.open(google_url)

            return f"Google par {search_query} search kar diya Boss."

    # ==========================================
    # YOUTUBE OPEN
    # ==========================================

    if (
        command == "youtube"
        or "youtube kholo" in command
        or "youtube open karo" in command
        or "youtube open kar" in command
    ):

        webbrowser.open("https://www.youtube.com")

        return "YouTube open kar diya Boss."

    # ==========================================
    # CLOSE APPLICATIONS
    # ==========================================

    if "chrome band" in command or "chrome close" in command:

        os.system("taskkill /f /im chrome.exe >nul 2>&1")

        return "Chrome band kar diya Boss."

    elif "edge band" in command or "edge close" in command:

        os.system("taskkill /f /im msedge.exe >nul 2>&1")

        return "Microsoft Edge band kar diya Boss."

    elif "notepad band" in command or "notepad close" in command:

        os.system("taskkill /f /im notepad.exe >nul 2>&1")

        return "Notepad band kar diya Boss."

    elif (
        "calculator band" in command
        or "calculator close" in command
        or "calc band" in command
    ):

        os.system("taskkill /f /im CalculatorApp.exe >nul 2>&1")
        os.system("taskkill /f /im calculator.exe >nul 2>&1")

        return "Calculator band kar diya Boss."

    elif "spotify band" in command or "spotify close" in command:

        os.system("taskkill /f /im Spotify.exe >nul 2>&1")

        return "Spotify band kar diya Boss."

    elif (
        "vs code band" in command
        or "vs code close" in command
        or "vscode band" in command
        or "vscode close" in command
    ):

        os.system("taskkill /f /im Code.exe >nul 2>&1")

        return "VS Code band kar diya Boss."

    # ==========================================
    # OPEN WEBSITES
    # ==========================================

    elif "google" in command:

        webbrowser.open("https://www.google.com")

        return "Google open kar diya Boss."

    elif "youtube" in command:

        webbrowser.open("https://www.youtube.com")

        return "YouTube open kar diya Boss."

    elif "github" in command:

        webbrowser.open("https://github.com")

        return "GitHub open kar diya Boss."

    elif "instagram" in command:

        webbrowser.open("https://www.instagram.com")

        return "Instagram open kar diya Boss."

    elif "gmail" in command:

        webbrowser.open("https://mail.google.com")

        return "Gmail open kar diya Boss."

    # ==========================================
    # WINDOWS APPLICATIONS
    # ==========================================

    elif "notepad" in command:

        subprocess.Popen("notepad.exe")

        return "Notepad open kar diya Boss."

    elif "calculator" in command or "calc" in command:

        subprocess.Popen("calc.exe")

        return "Calculator open kar diya Boss."

    elif "file explorer" in command or "explorer" in command:

        subprocess.Popen("explorer.exe")

        return "File Explorer open kar diya Boss."

    elif "settings" in command:

        os.system("start ms-settings:")

        return "Windows Settings open kar diya Boss."

    # ==========================================
    # CHROME
    # ==========================================

    elif "chrome" in command:

        paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expandvars(
                r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
            )
        ]

        for path in paths:

            if os.path.exists(path):

                subprocess.Popen([path])

                return "Chrome open kar diya Boss."

        try:

            os.system("start chrome")

            return "Chrome open kar diya Boss."

        except:

            return "Boss, Chrome nahi mila."

    # ==========================================
    # EDGE
    # ==========================================

    elif "edge" in command:

        os.system("start msedge")

        return "Microsoft Edge open kar diya Boss."

    # ==========================================
    # VS CODE
    # ==========================================

    elif (
        "vs code" in command
        or "visual studio code" in command
        or "vscode" in command
    ):

        try:

            subprocess.Popen("code")

            return "VS Code open kar diya Boss."

        except:

            return "Boss, VS Code nahi mila."

    # ==========================================
    # SPOTIFY
    # ==========================================

    elif "spotify" in command:

        os.system("start spotify")

        return "Spotify open kar diya Boss."

    # ==========================================
    # TIME
    # ==========================================

    elif "time" in command:

        current_time = datetime.now().strftime("%I:%M %p")

        return f"Boss, abhi time {current_time} hai."

    # ==========================================
    # DATE
    # ==========================================

    elif "date" in command or "today" in command:

        current_date = datetime.now().strftime("%d %B %Y")

        return f"Boss, aaj {current_date} hai."

    # ==========================================
    # INSTALLED APP SEARCH
    # ==========================================

    app_opened = find_installed_app(command)

    if app_opened:

        return f"{app_opened} open kar diya Boss."

    # ==========================================
    # NO COMMAND
    # ==========================================

    return None