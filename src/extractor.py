import os
import sys
import json
import argparse
from datetime import datetime

try:
    import magic
except ImportError:
    magic = None

try:
    from PIL import Image, ExifTags
except ImportError:
    Image = None

try:
    from PyPDF2 import PdfReader
except ImportError:
    PdfReader = None

try:
    import docx
except ImportError:
    docx = None

try:
    from tinytag import TinyTag
except ImportError:
    TinyTag = None

from termcolor import colored
import colorama

colorama.init(autoreset=True)

def print_banner():
    banner = """
    ███╗   ███╗███████╗████████╗ █████╗ ██████╗  █████╗ ████████╗ █████╗ 
    ████╗ ████║██╔════╝╚══██╔══╝██╔══██╗██╔══██╗██╔══██╗╚══██╔══╝██╔══██╗
    ██╔████╔██║█████╗     ██║   ███████║██║  ██║███████║   ██║   ███████║
    ██║╚██╔╝██║██╔══╝     ██║   ██╔══██║██║  ██║██╔══██║   ██║   ██╔══██║
    ██║ ╚═╝ ██║███████╗   ██║   ██║  ██║██████╔╝██║  ██║   ██║   ██║  ██║
    ╚═╝     ╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝
    Forensic Metadata Extractor
    Author: Muhammet Özkaya
    """
    print(colored(banner, "cyan", attrs=["bold"]))

def get_decimal_from_dms(dms, ref):
    """ Converts GPS DMS (Degrees, Minutes, Seconds) to Decimal format. """
    try:
        deg = float(dms[0])
        min = float(dms[1])
        sec = float(dms[2])
        decimal = deg + (min / 60.0) + (sec / 3600.0)
        if ref in ['S', 'W']:
            decimal = -decimal
        return decimal
    except Exception:
        return None

def extract_image_metadata(filepath):
    """ Extracts EXIF metadata and GPS info from images. """
    data = {"type": "Image"}
    try:
        with Image.open(filepath) as img:
            data["format"] = img.format
            data["mode"] = img.mode
            data["size"] = img.size
            if hasattr(img, "_getexif") and img._getexif():
                exif = img._getexif()
                if exif:
                    data["exif"] = {}
                    gps_info = {}
                    for tag, val in exif.items():
                        tag_name = ExifTags.TAGS.get(tag, tag)
                        if tag_name == "GPSInfo":
                            for t in val:
                                sub_tag = ExifTags.GPSTAGS.get(t, t)
                                gps_info[sub_tag] = val[t]
                        else:
                            if isinstance(val, (str, int, float, tuple)):
                                data["exif"][str(tag_name)] = str(val)
                    
                    # Convert GPS mapping to Maps URL
                    if "GPSLatitude" in gps_info and "GPSLongitude" in gps_info:
                        lat_ref = gps_info.get("GPSLatitudeRef", "N")
                        lon_ref = gps_info.get("GPSLongitudeRef", "E")
                        lat = get_decimal_from_dms(gps_info["GPSLatitude"], lat_ref)
                        lon = get_decimal_from_dms(gps_info["GPSLongitude"], lon_ref)
                        if lat is not None and lon is not None:
                            maps_url = f"https://www.google.com/maps?q={lat},{lon}"
                            data["gps"] = {
                                "latitude": lat,
                                "longitude": lon,
                                "maps_url": maps_url
                            }
    except Exception as e:
        data["error"] = str(e)
    return data

def extract_pdf_metadata(filepath):
    """ Extracts Document metadata like Author, Creator, etc from PDF. """
    data = {"type": "PDF"}
    try:
        reader = PdfReader(filepath)
        data["page_count"] = len(reader.pages)
        meta = reader.metadata
        if meta:
            data["author"] = meta.author
            data["creator"] = meta.creator
            data["producer"] = meta.producer
            data["creation_date"] = meta.creation_date
    except Exception as e:
        data["error"] = str(e)
    return data

def extract_docx_metadata(filepath):
    """ Extracts Core Properties from DOCX files. """
    data = {"type": "DOCX"}
    try:
        doc = docx.Document(filepath)
        props = doc.core_properties
        data["author"] = props.author
        data["last_modified_by"] = props.last_modified_by
        data["created"] = str(props.created) if props.created else None
        data["modified"] = str(props.modified) if props.modified else None
        data["revision"] = props.revision
    except Exception as e:
        data["error"] = str(e)
    return data

def extract_media_metadata(filepath):
    """ Extracts media metadata like Duration, Bitrate, etc from MP4/media files. """
    data = {"type": "Media"}
    try:
        tag = TinyTag.get(filepath)
        data["duration_seconds"] = tag.duration
        data["filesize_bytes"] = tag.filesize
        data["bitrate_kbps"] = tag.bitrate
        data["artist"] = tag.artist
        data["title"] = tag.title
    except Exception as e:
        data["error"] = str(e)
    return data

def main():
    parser = argparse.ArgumentParser(description="Forensic Metadata Extractor (DFIR Tool)")
    parser.add_argument("-f", "--file", required=True, help="Hedef dosya yolu")
    parser.add_argument("-o", "--output", help="Çıktı JSON raporunun kaydedileceği konum")
    
    args = parser.parse_args()
    
    print_banner()
    
    filepath = args.file
    if not os.path.exists(filepath):
        print(colored(f"[-] Hata: Dosya bulunamadı -> {filepath}", "red"))
        sys.exit(1)
        
    print(colored(f"[*] Analiz başlatılıyor: {filepath}", "cyan"))
    
    report = {
        "file": filepath,
        "analysis_time": datetime.now().isoformat(),
        "metadata": {}
    }
    
    # 1. Gerçek Dosya Türü Tespiti (Magic Bytes)
    if magic:
        try:
            mime_type = magic.from_file(filepath, mime=True)
            magic_desc = magic.from_file(filepath)
            report["magic"] = {"mime": mime_type, "description": magic_desc}
            print(colored(f"[+] Magic Bytes Format: {mime_type} | {magic_desc}", "green"))
        except Exception as e:
            print(colored(f"[-] Magic Bytes okuma hatası: {e}", "red"))
    else:
        print(colored("[!] 'python-magic' kütüphanesi aktif değil, magic analiz atlanıyor.", "yellow"))
        
    # 2. Uzantı Odaklı Meta Veri Çıkarımı
    ext = os.path.splitext(filepath)[1].lower()
    
    if ext in [".jpg", ".jpeg", ".png"]:
        report["metadata"] = extract_image_metadata(filepath)
    elif ext == ".pdf":
        report["metadata"] = extract_pdf_metadata(filepath)
    elif ext == ".docx":
        report["metadata"] = extract_docx_metadata(filepath)
    elif ext in [".mp4", ".mp3", ".avi", ".wav"]:
        report["metadata"] = extract_media_metadata(filepath)
    else:
        print(colored(f"[!] Belirtilen format ({ext}) için özel modül yok. Temel analiz yapılacak.", "yellow"))
        report["metadata"]["size_bytes"] = os.path.getsize(filepath)
        
    # 3. Sonuçların Ekrana Yazdırılması
    meta_info = report.get("metadata", {})
    if "error" in meta_info:
        print(colored(f"[-] Meta veri ayrıştırma hatası: {meta_info['error']}", "red"))
    else:
        for k, v in meta_info.items():
            if k == "gps":
                print(colored(f"\n[+] OSINT / GPS Verisi Bulundu!", "green", attrs=["bold"]))
                print(colored(f"    -> Enlem / Boylam: {v.get('latitude')}, {v.get('longitude')}", "green"))
                print(colored(f"    -> Google Maps: {v.get('maps_url')}", "cyan", attrs=["underline"]))
            elif k == "exif" and isinstance(v, dict):
                print(colored(f"[+] EXIF Verisi başarıyla çıkarıldı ({len(v)} alan).", "green"))
            elif isinstance(v, dict):
                for sub_k, sub_v in v.items():
                    print(colored(f"    - {sub_k}: {sub_v}", "cyan"))
            else:
                if v is not None:
                    print(colored(f"[+] {str(k).capitalize()}: {v}", "green"))
                
    # 4. JSON Formata Kaydetme
    if args.output:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                json.dump(report, f, indent=4, ensure_ascii=False)
            print(colored(f"\n[*] Analiz Raporu JSON olarak oluşturuldu -> {args.output}", "cyan", attrs=["bold"]))
        except Exception as e:
            print(colored(f"[-] JSON rapor kaydetme hatası: {e}", "red"))

if __name__ == "__main__":
    main()
