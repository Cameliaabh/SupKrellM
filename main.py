from pathlib import Path
import metrics
import html_report

def main():
    data = metrics.collect_all_metrics()

  
    output_path = Path("rapport_supkrellm.html")

  
    html_report.generate_html_report(data, output_path)

    print(f"Rapport généré : {output_path}")

if __name__ == "__main__":
    main()
