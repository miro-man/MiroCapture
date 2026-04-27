import subprocess
import time
import os

def start_pro_record():
    print("--- 🔥 MiroCapture PRO v2.0 (2026) ---")
    print("🚀 Preparing Audio & Video stream...")

    # اسم الملف وتاريخ اليوم
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f"Miro_Record_{timestamp}.mkv"

    # أمر التشغيل الاحترافي
    # --record: لحفظ الفيديو
    # --audio-source=output: لسجل الصوت الداخلي (تيك توك، إلخ)
    # --no-display: لتقليل الضغط على المعالج
    # أمر التشغيل الاحترافي المحدث لنسخة 2026
    # التعديلات الجديدة للوصول للكمال:
    # التعديل الذهبي لسماع الصوت أثناء التسجيل:
    # التعديل الذهبي لسماع الصوت أثناء التسجيل:
    cmd = [
        "scrcpy", 
        "--record", filename,
        "--audio-source", "output", 
        # حذفنا --no-audio-playback لكي تسمع الصوت من الكمبيوتر
        "--video-bit-rate", "25M",
        "--max-fps", "60",
        "--no-playback", 
        "--audio-buffer", "40",    # لتقليل التأخير (Latency) لدرجة لا تلاحظها
        "--audio-bit-rate", "192K" # جودة صوت احترافية (Studio Quality)
    ]

    try:
        print(f"🔴 جاري التسجيل الآن في ملف: {filename}")
        print("💡 افتح تيك توك الآن... واضغط Ctrl+C هنا للتوقف.")
        
        # تشغيل العملية
        process = subprocess.Popen(cmd)
        process.wait()

    except KeyboardInterrupt:
        print("\n✅ تم إنهاء التسجيل وحفظ الملف بنجاح!")
    except Exception as e:
        print(f"❌ حدث خطأ غير متوقع: {e}")

if __name__ == "__main__":
    start_pro_record()