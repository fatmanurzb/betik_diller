from pathlib import Path
from src.dosya_islemleri import read_csv, write_json, write_text
from src.processing import clean_data, stats, build_report

def main():
    # Base path olarak exercise klasörünü alıyoruz
    base_path = Path(__file__).parent.parent  # src -> exercise

    # CSV ve çıktılar data klasörü içinde
    data_path = base_path / "data"
    read_doc = data_path / "people.csv"
    cleaned_json = data_path / "cleaned_data.json"
    stats_json = data_path / "stats.json"
    report_txt = data_path / "report.txt"

    # 1. CSV dosyasını oku
    rows = read_csv(read_doc)

    # 2. Veriyi temizle
    cleaned_rows = clean_data(rows)

    # 3. Temizlenmiş veriyi JSON olarak kaydet
    write_json(cleaned_json, cleaned_rows)

    # 4. İstatistikleri üret
    st = stats(cleaned_rows)

    # 5. İstatistikleri JSON olarak kaydet
    write_json(stats_json, st)

    # 6. Raporu .txt dosyasına kaydet
    write_text(report_txt, build_report(st))

    print(f"✅ İşlem tamamlandı: Veriler '{data_path}' klasörüne kaydedildi.")

if __name__ == "__main__":
    main()
