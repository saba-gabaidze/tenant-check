
This script sends a PATCH to change a product's price, then checks with a second GET whether the change was really saved.
Set the environment variables REVIEW_USER and REVIEW_PASS, then run python check.py in the terminal.
Install httpx first, and if the output says NOT CHANGED, the server accepted the PATCH but did not save it.
