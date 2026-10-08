from .database import connect

def save(record, db="reelscope.db"):
    con = connect(db)
    con.execute("""INSERT INTO analyses
        (dataset_name,dataset_hash,analyzed_at,reel_count,average_views,average_engagement,top_reel,average_score)
        VALUES (?,?,?,?,?,?,?,?)""",
        (record["dataset_name"],record["dataset_hash"],record["analyzed_at"],record["reel_count"],
         record.get("average_views"),record.get("average_engagement_rate"),record.get("top_reel"),record.get("average_score")))
    con.commit(); con.close()

def list_history(db="reelscope.db"):
    con = connect(db)
    rows = con.execute("SELECT * FROM analyses ORDER BY analyzed_at DESC").fetchall()
    con.close()
    return rows

def delete_analysis(analysis_id, db="reelscope.db"):
    con = connect(db); con.execute("DELETE FROM analyses WHERE id=?", (analysis_id,)); con.commit(); con.close()

def clear_history(db="reelscope.db"):
    con = connect(db); con.execute("DELETE FROM analyses"); con.commit(); con.close()
