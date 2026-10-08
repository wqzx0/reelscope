from datetime import datetime
def manual_reel():
    return {
        "reel_id": input("Reel ID: ").strip(),
        "title": input("Title: ").strip(),
        "published_at": datetime.now().isoformat(),
        "views": float(input("Views: ") or 0),
        "likes": float(input("Likes: ") or 0),
        "comments": float(input("Comments: ") or 0),
        "shares": float(input("Shares: ") or 0),
        "saves": float(input("Saves: ") or 0),
    }
