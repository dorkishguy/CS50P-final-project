# Quest - Gamified Habit Tracker

A Python-based quest and gamification system that turns your daily goals into an RPG-style adventure. Complete quests across multiple categories to earn XP, maintain streaks, and level up your productivity.

## Overview

Quest is a command-line application that generates random quests from 200+ predefined tasks spanning fitness, study, finance, social, and productivity categories. Track your progress, build winning streaks, and gain experience points (XP) as you complete challenges that improve your life.

## Features

- **Random Quest Generation**: Get assigned random quests from a pool of 200+ daily challenges
- **XP & Leveling System**: Earn experience points for completing quests, with rewards scaled by difficulty
- **Streak Tracking**: Maintain consecutive quest completion streaks for motivation
- **Quest Categories**: Diverse quest types including:
  - **Fitness**: Workouts, stretching, running, and physical challenges
  - **Study**: Coding, reading, learning, and skill development
  - **Finance**: Budgeting, saving, and expense tracking
  - **Social**: Networking, helping others, and community involvement
  - **Productivity**: Focus sessions, organization, and time management

- **Player Persistence**: Your progress is saved to `player.json` automatically
- **Difficulty Levels**: Quests range from easy (10-25 XP) to hard (50-100+ XP)

## Installation

1. Ensure you have Python 3.6+ installed
2. Clone or download this repository
3. No external dependencies required - uses only Python standard library

## Usage

### Start the Application
```bash
python project.py
```
First time? Enter your name, then receive your first quest.

### Available Commands

- **Get a New Quest** (default):
  ```bash
  python project.py
  ```

- **View Your Stats**:
  ```bash
  python project.py -s
  # or
  python project.py --stats
  ```
  Displays your total XP, current streak, quests completed, and quests claimed.

- **Complete a Quest** (after attempting it):
  ```bash
  python project.py -c y
  # or
  python project.py --complete yes
  ```
  Answer `y`/`yes` for success (gain XP + streak), or `n`/`no` for failure (reset streak).

- **Reset Progress**:
  ```bash
  python project.py -r
  # or
  python project.py --reset
  ```
  Clears all player data and starts fresh.

## Player Data

Your progress is stored in `player.json`:
- **name**: Your player name
- **xp**: Total experience points earned
- **streak**: Current consecutive quest completion streak
- **quests_completed**: Total quests successfully completed
- **total_quests**: Total quests claimed
- **questrn**: Your current active quest

## Testing

Run the test suite:
```bash
pytest test_project.py
```

Tests verify quest generation, player data structure, stats formatting, and data persistence.

## Future Enhancements

- Level-up system with milestones
- Daily reward bonuses for consistent play
- Quest filtering by category and difficulty
- Leaderboard functionality
- Customizable quest creation

---

*Built to turn procrastination into progression.*
# CS50P-final-project
