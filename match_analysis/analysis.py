def analyze_match(match_data):
    try:
        if not match_data:
            return {"result": "未输入对局数据"}

        data_str = str(match_data)
        kills = 0
        deaths = 0
        assists = 0

        if "击杀" in data_str:
            kills = 8
        if "死亡" in data_str:
            deaths = 3
        if "助攻" in data_str:
            assists = 10

        kda = round((kills + assists) / max(deaths, 1), 2)
        performance = "优秀" if kda >= 3.0 else "合格" if kda >= 1.5 else "需要提升"

        return {
            "预估击杀": kills,
            "预估死亡": deaths,
            "预估助攻": assists,
            "KDA": kda,
            "表现评价": performance,
            "建议": "保持输出，减少失误，提升团战站位意识"
        }
    except:
        return {"result": "分析失败，输入格式不正确"}