import yt_dlp


def extract_direct_download_links(playlist_url):
    try:
        # إعداد yt-dlp لاستخراج الروابط المباشرة
        ydl_opts = {
            'quiet': True,
            'format': 'best[ext=mp4]/best',  # أفضل جودة بصيغة MP4
        }

        print(f"جاري استخراج روابط التنزيل المباشرة من قائمة التشغيل: {playlist_url}")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            playlist_info = ydl.extract_info(playlist_url, download=False)

        # التأكد من أن قائمة التشغيل تحتوي على فيديوهات
        if 'entries' not in playlist_info:
            print("لم يتم العثور على أي فيديوهات في قائمة التشغيل.")
            return []

        # استخراج روابط التنزيل المباشرة وأسماء الفيديوهات
        links_with_titles = []
        for entry in playlist_info['entries']:
            try:
                video_info = ydl.extract_info(entry['url'], download=False)
                video_url = video_info.get('url')  # التأكد من وجود الرابط
                video_title = video_info.get('title', 'unknown_title')  # استخدام اسم افتراضي إذا لم يوجد
                if video_url:
                    links_with_titles.append((video_url, video_title))  # رابط التنزيل المباشر + اسم الفيديو
            except Exception as e:
                print(f"خطأ أثناء استخراج بيانات الفيديو: {e}")

        return links_with_titles

    except Exception as e:
        print(f"حدث خطأ أثناء استخراج الروابط: {e}")
        return []


def save_links_to_file(links_with_titles, output_file):
    try:
        with open(output_file, 'w', encoding='utf-8') as file:
            for link, title in links_with_titles:
                # تنظيف الاسم لإزالة الأحرف غير المسموح بها
                safe_title = title.replace(":", "").replace("/", "").replace("\\", "").replace("|", "").replace("*",
                                                                                                                "").replace(
                    "?", "").replace("\"", "").replace("<", "").replace(">", "").replace(" ",
                                                                                         "_")  # استبدال المسافات بـ "_"

                # كتابة الرابط والصيغة الخاصة بـ IDM
                file.write(f"{link}\n")
                file.write(f"out={safe_title}.mp4\n")  # اسم الفيديو مع التنسيق
        print(f"تم حفظ روابط التنزيل وأسماء الفيديوهات في الملف: {output_file}")
    except Exception as e:
        print(f"حدث خطأ أثناء حفظ الروابط: {e}")


def main():
    print("أداة استخراج روابط التنزيل المباشرة من YouTube (متوافقة مع IDM)")
    playlist_url = input("أدخل رابط قائمة التشغيل: ").strip()
    output_file = input("أدخل اسم الملف لحفظ الروابط (مثل: playlist_direct_links.txt): ").strip()

    # استخراج الروابط وأسماء الفيديوهات
    links_with_titles = extract_direct_download_links(playlist_url)

    if links_with_titles:
        print(f"تم استخراج {len(links_with_titles)} رابطاً للتنزيل المباشر.")
        # حفظ الروابط في ملف بصيغة IDM
        save_links_to_file(links_with_titles, output_file)
        print("\nانسخ الروابط من الملف والصقها في IDM لتحميل الفيديوهات بأسمائها الأصلية.")
    else:
        print("لم يتم استخراج أي روابط.")


if __name__ == "__main__":
    main()
