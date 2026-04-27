import flet as ft
import subprocess

def main(page: ft.Page):
    page.title = "MiroCapture PRO"
    page.theme_mode = ft.ThemeMode.DARK
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # نستخدم نصوص بسيطة بدون أيقونات لضمان الظهور
    title = ft.Text("MIRO CAPTURE v1.0", size=35, weight="bold", color="orange")
    status = ft.Text("الحالة: جاهز", size=20, color="white")

    def start_record(e):
        status.value = "🔴 جاري التسجيل..."
        status.color = "red"
        page.update()
        # أمر التسجيل المباشر
        subprocess.Popen("adb shell screenrecord --bit-rate 20000000 /sdcard/Miro_Record.mp4", shell=True)

    def stop_record(e):
        status.value = "✅ تم الحفظ"
        status.color = "green"
        subprocess.run("adb shell pkill -INT screenrecord", shell=True)
        page.update()

    # إضافة العناصر بشكل مباشر وبسيط
    page.add(
        title,
        ft.Divider(height=20),
        status,
        ft.Divider(height=40),
        ft.ElevatedButton("بدء التسجيل (START)", on_click=start_record, width=200, height=60),
        ft.Text(""), # مسافة
        ft.ElevatedButton("إيقاف وحفظ (STOP)", on_click=stop_record, bgcolor="red", color="white", width=200, height=60),
    )
    
    page.update()

if __name__ == "__main__":
    # سنغير وضع العرض إلى نافذة عادية لكن بتبسيط المحرك
    ft.app(target=main)