def generate_html_report(data, output_path):

    general = data["general"]
    memory = data["memory"]
    network = data["network"]
    disks = data["disk"]
    temperature = data["temperature"]
    power = data["power"]
    process = data["process"]
    web = data["web"]

    def block(title, content):
        return f"""
        <div class="card">
            <h2>{title}</h2>
            {content}
        </div>
        """

    html = f"""
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Rapport Système</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #000;     
            margin: 0;
            padding: 20px;
            text-align: center;
            color: white;          
        }}

        h1 {{
            font-size: 32px;
            margin-bottom: 30px;
            color: green;        
            text-decoration: underline; 
        }}

        .container {{
            display: flex;
            flex-direction: column;
            gap: 25px;
            width: 90%;
            max-width: 900px;
            margin: auto;
        }}

        .card {{
            background: #111;      
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.6);
            text-align: left;
        }}

        .card h2 {{
            color: green ;        
            text-decoration: underline;
            margin-top: 0;
        }}

        ul {{
            padding-left: 20px;
        }}
    </style>


</head>

<body>
    <h1>Rapport Système</h1>
    <div class="container">
    """

    html += block("Informations générales", f"""
        <p><strong>Date :</strong> {general['report_datetime']['value']}</p>
        <p><strong>Nom d'hôte :</strong> {general['hostname']['value']}</p>
        <p><strong>Version noyau :</strong> {general['kernel']}</p>
        <p><strong>Uptime :</strong> {general['uptime']}</p>
    """)

    
    html += block("Mémoire", f"""
        <p><strong>Mémoire totale :</strong> {memory.get('MemTotal', 'N/A')}</p>
        <p><strong>Utilisée :</strong> {memory.get('MemFree', 'N/A')}</p>
        <p><strong>Disponible :</strong> {memory.get('MemAvailable', 'N/A')}</p>
    """)

   
    net_html = "<ul>"
    for name, stats in network.items():
        net_html += f"<li>{name} : reçus {stats['rx']} o, envoyés {stats['tx']} o</li>"
    net_html += "</ul>"
    html += block("Réseau", net_html)

    disk_html = "<ul>"
    for d in disks:
        disk_html += f"<li>{d['filesystem']} — {d['used']} / {d['size']} (libre : {d['avail']})</li>"
    disk_html += "</ul>"
    html += block("Disques", disk_html)

    
    if temperature:
        t_html = "<ul>"
        for k,v in temperature.items():
            t_html += f"<li>{k} : {v}</li>"
        t_html += "</ul>"
    else:
        t_html = "Aucun capteur détecté"
    html += block("Température", t_html)

    
    if power:
        p_html = "<ul>"
        for name, val in power.items():
            p_html += f"<li>{name} : {val}</li>"
        p_html += "</ul>"
    else:
        p_html = "Aucun périphérique d'alimentation détecté"
    html += block("Alimentation", p_html)

   
    proc_html = "<ul>"
    for p in process:
        proc_html += f"<li>{' '.join(p)}</li>"
    proc_html += "</ul>"
    html += block("Processus", proc_html)

   
    web_html = "<ul>"
    for k,v in web.items():
        web_html += f"<li>{k} : {v}</li>"
    web_html += "</ul>"
    html += block("Services Web", web_html)

    html += """
    </div>
</body>
</html>
"""

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
