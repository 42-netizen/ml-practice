# Python tip: .lower() and .strip()

They clean up what the user types so your `if` checks still match.

- `.lower()` turns all letters lowercase: `"Add"` or `"ADD"` → `"add"`.
- `.strip()` removes extra spaces at the start and end: `"  add "` → `"add"`.
- Chain both: `choice = input("Add or subtract? ").lower().strip()`

Why: Python treats capital and lowercase letters as different, so typing `Add` would fail `choice == "add"` without them. The iPad auto-capitalizes the first letter, so these help a lot.
