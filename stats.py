stats = {
    "total_queries": 0,
    "keywords": {},
    "slowest_query": {"time": 0, "query": ""}
}

def update_stats(question, sql, exec_time):
    stats["total_queries"] += 1

    for word in question.split():
        stats["keywords"][word] = stats["keywords"].get(word, 0) + 1

    if exec_time > stats["slowest_query"]["time"]:
        stats["slowest_query"] = {
            "time": exec_time,
            "query": sql
        }

    return stats