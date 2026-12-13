from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# إعداد متصفح Chrome
options = webdriver.ChromeOptions()
options.add_argument('--headless')  # تشغيل بدون واجهة
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')

# تحميل WebDriver
driver = webdriver.Chrome(options=options)


def get_youtube_playlist_links(playlist_url):
    try:
        # فتح رابط قائمة التشغيل
        driver.get(playlist_url)
        time.sleep(5)  # انتظار تحميل الصفحة

        # التمرير لأسفل لتحميل جميع الفيديوهات
        last_height = driver.execute_script("return document.documentElement.scrollHeight")
        while True:
            driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            time.sleep(3)
            new_height = driver.execute_script("return document.documentElement.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

        # استخراج الروابط من قائمة التشغيل
        video_elements = driver.find_elements(By.CSS_SELECTOR,
                                              "a.yt-simple-endpoint.style-scope.ytd-playlist-video-renderer")
        video_links = [video.get_attribute("href") for video in video_elements if video.get_attribute("href")]

        # حذف الروابط المكررة
        video_links = list(set(video_links))

        print(f"تم استخراج {len(video_links)} رابط:")
        for link in video_links:
            print(link)

        # حفظ الروابط في ملف نصي
        with open("youtube_playlist_links.txt", "w") as file:
            file.write("\n".join(video_links))

        print("تم حفظ الروابط في ملف youtube_playlist_links.txt")
        return video_links

    except Exception as e:
        print(f"حدث خطأ: {e}")

    finally:
        driver.quit()


# إدخال رابط قائمة التشغيل
playlist_url = input("أدخل رابط قائمة التشغيل: ")
get_youtube_playlist_links(playlist_url)
