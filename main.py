"""
main.py — Entry point. Imports and orchestrates all modules.
Demonstrates: Module integration, control flow, loops, error handling.
"""

import sys
from models.user import User
from modules.database import DatabaseModule
from modules.processor import ProcessorModule
from modules.ui import UserInterfaceModule


def run():
    """Main application loop."""
    db = DatabaseModule()
    processor = ProcessorModule()
    ui = UserInterfaceModule()

    # Load saved users from disk
    users = db.load_users()

    # ── main loop ─────────────────────────────────────────────────────────────
    while True:
        choice = ui.main_menu()

        if choice == 0:
            ui.info("Goodbye! Stay healthy!")
            sys.exit(0)

        elif choice == 1:
            # Register new user
            info = ui.collect_user_info()
            if info["name"] in users:
                ui.error(f"User '{info['name']}' already exists.")
            else:
                users[info["name"]] = User(**info)
                db.save_users(users)
                ui.success(f"User '{info['name']}' registered!")
            ui.pause()

        elif choice == 2:
            # Select user → user sub-menu
            username = ui.pick_user(users)
            if not username:
                ui.pause()
                continue

            user = users[username]

            # ── user sub-loop ─────────────────────────────────────────────
            while True:
                sub = ui.user_menu(username)

                if sub == 0:
                    break   # back to main menu

                elif sub == 1:
                    # Log weight
                    weight = ui.collect_weight()
                    try:
                        entry = processor.create_bmi_entry(weight, user.height_cm)
                        user.add_entry(entry)
                        db.save_entry(username, entry)
                        ui.success(entry.get_summary())
                    except Exception as e:
                        ui.error(f"Could not log entry: {e}")
                    ui.pause()

                elif sub == 2:
                    # View history
                    entries = db.load_entries(username)
                    ui.show_entry_history(entries)
                    ui.pause()

                elif sub == 3:
                    # ASCII graph
                    entries = db.load_entries(username)
                    graph = processor.ascii_graph(entries)
                    print(graph)
                    ui.pause()

                elif sub == 4:
                    # Statistics
                    entries = db.load_entries(username)
                    stats = processor.calculate_stats(entries)
                    ui.show_stats(stats)
                    ui.pause()

                elif sub == 5:
                    # Ideal weight
                    weight_range = processor.get_ideal_weight_range(user.height_cm)
                    ui.show_ideal_weight(user.height_cm, weight_range)
                    ui.pause()

        elif choice == 3:
            # List all users
            ui.header("ALL USERS")
            if not users:
                ui.info("No users registered yet.")
            else:
                for name, user in users.items():    # for loop over dict
                    print(f"  • {user.get_info()}")
            ui.pause()


if __name__ == "__main__":
    run()
