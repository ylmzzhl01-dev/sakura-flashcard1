import flet as ft

# --- RENK PALETİ ---
BG_COLOR = "#FFF0F5"       # Lavender Blush
CARD_FRONT = "#FFFDD0"     # Cream
CARD_BACK = "#FFE4E1"      # Misty Rose
TEXT_MAIN = "#4A3225"      # Kahverengi tonu
ACCENT_PINK = "#FFB7C5"    # Sakura Pembesi
ACCENT_HOVER = "#FFA07A"   # Light Salmon
BORDER_COLOR = "#E6A8B2"   # Yumuşak Pembe Çerçeve

def main(page: ft.Page):
    page.title = "🌸 Sakura Academy - Flashcards 🌸"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = BG_COLOR
    
    # Mobil cihazlar için kaydırma desteği
    page.scroll = ft.ScrollMode.AUTO

    # --- KART VERİLERİ YÖNETİMİ (Client Storage) ---
    def load_cards():
        if page.client_storage.contains_key("sakura_cards"):
            return page.client_storage.get("sakura_cards")
        else:
            default_cards = [
                {"front": "🌸 Konnichiwa (こんにちは)", "back": "Merhaba"},
                {"front": "🏫 Sensei (せんせい)", "back": "Öğretmen"},
                {"front": "✨ Senpai (せんぱい)", "back": "Üst dönem / Kıdemli öğrenci"},
                {"front": "🎒 Otouto (おとうと)", "back": "Erkek kardeş"},
                {"front": "🍱 Bento (べんとう)", "back": "Sevimli okul öğle yemeği kutusu"}
            ]
            page.client_storage.set("sakura_cards", default_cards)
            return default_cards

    def save_cards():
        page.client_storage.set("sakura_cards", cards)

    cards = load_cards()
    current_index = [0] # List içinde tutarak global mutasyonu kolaylaştırıyoruz
    is_flipped = [False]

    # --- UI BİLEŞENLERİ REFLERİ VEYA DOĞRUDAN TANIMLAR ---
    header_text = ft.Text(
        "🌸 SAKURA ACADEMY 🌸\n- Çalışma Günlüğü -",
        size=24,
        weight=ft.FontWeight.BOLD,
        color=TEXT_MAIN,
        text_align=ft.TextAlign.CENTER
    )
    
    progress_text = ft.Text(
        text_align=ft.TextAlign.CENTER,
        size=14,
        italic=True,
        color=TEXT_MAIN
    )

    card_label = ft.Text(
        "",
        size=20,
        weight=ft.FontWeight.BOLD,
        color=TEXT_MAIN,
        text_align=ft.TextAlign.CENTER
    )

    # Flashcard Kutusu
    card_container = ft.Container(
        content=ft.Center(content=card_label),
        bgcolor=CARD_FRONT,
        border=ft.border.all(3, BORDER_COLOR),
        border_radius=15,
        padding=20,
        height=220,
        expand=True,
        animate_opacity=300,
        shadow=ft.BoxShadow(blur_radius=10, color="#20000000")
    )

    hint_text = ft.Text(
        "✨ Çevirmek için kartın üzerine tıkla! ✨",
        size=12,
        italic=True,
        color=TEXT_MAIN
    )

    # Input alanları
    entry_front = ft.TextField(
        label="Ön Yüz (Soru)", 
        border_color=BORDER_COLOR, 
        label_style=ft.TextStyle(color=TEXT_MAIN),
        color=TEXT_MAIN,
        cursor_color=TEXT_MAIN
    )
    entry_back = ft.TextField(
        label="Arka Yüz (Cevap)", 
        border_color=BORDER_COLOR,
        label_style=ft.TextStyle(color=TEXT_MAIN),
        color=TEXT_MAIN,
        cursor_color=TEXT_MAIN
    )

    # --- FONKSİYONLAR ---
    def update_card_ui():
        if not cards:
            card_label.value = "Hiç kart kalmadı! 🌸\nAşağıdan yeni kart ekleyebilirsin."
            card_container.bgcolor = CARD_FRONT
            progress_text.value = "Kart: 0/0 🌸"
        else:
            idx = current_index[0]
            card = cards[idx]
            if is_flipped[0]:
                card_label.value = card["back"]
                card_container.bgcolor = CARD_BACK
            else:
                card_label.value = card["front"]
                card_container.bgcolor = CARD_FRONT
            progress_text.value = f"Kart: {idx + 1}/{len(cards)} 🌸"
        page.update()

    def flip_card(e):
        if cards:
            is_flipped[0] = not is_flipped[0]
            update_card_ui()

    card_container.on_click = flip_card

    def next_card(e):
        if cards:
            current_index[0] = (current_index[0] + 1) % len(cards)
            is_flipped[0] = False
            update_card_ui()

    def prev_card(e):
        if cards:
            current_index[0] = (current_index[0] - 1) % len(cards)
            is_flipped[0] = False
            update_card_ui()

    def add_card(e):
        front = entry_front.value.strip()
        back = entry_back.value.strip()

        if not front or not back:
            page.open(ft.AlertDialog(title=ft.Text("🌸 Uyarı 🌸"), content=ft.Text("Lütfen kartın hem ön hem de arka yüzünü doldur, tatlı çocuk!")))
            return

        cards.append({"front": front, "back": back})
        save_cards()
        
        entry_front.value = ""
        entry_back.value = ""
        
        if len(cards) == 1:
            current_index[0] = 0
        
        is_flipped[0] = False
        update_card_ui()
        
        # Başarılı snackbar bildirimi
        page.show_snack_bar(ft.SnackBar(ft.Text("Yeni bilgi kartı günlüğüne başarıyla eklendi! ✨"), bgcolor=ACCENT_PINK))

    def delete_card(e):
        if not cards:
            page.open(ft.AlertDialog(title=ft.Text("🌸 Uyarı 🌸"), content=ft.Text("Silinecek hiç kart yok!")))
            return

        def confirm_delete(choice_e):
            page.close(dialog)
            if choice_e.control.text == "Evet":
                cards.pop(current_index[0])
                save_cards()
                if current_index[0] >= len(cards) and cards:
                    current_index[0] = len(cards) - 1
                is_flipped[0] = False
                update_card_ui()
                page.show_snack_bar(ft.SnackBar(ft.Text("Kart başarıyla silindi. ✨"), bgcolor="#FF8080"))

        dialog = ft.AlertDialog(
            title=ft.Text("🌸 Kartı Sil 🌸"),
            content=ft.Text("Bu bilgi kartını günlüğünden kalıcı olarak silmek istiyor musun?"),
            actions=[
                ft.TextButton("Evet", on_click=confirm_delete),
                ft.TextButton("Hayır", on_click=lambda _: page.close(dialog))
            ]
        )
        page.open(dialog)

    # Arka plan görseli değiştirme (Web URL'si mantığı mobil APK için en kararlısıdır)
    def change_background(e):
        url_input = ft.TextField(label="Resim URL'si girin", border_color=BORDER_COLOR)
        
        def save_bg_url(se):
            if url_input.value:
                page.client_storage.set("bg_img_url", url_input.value)
                bg_image_control.src = url_input.value
                bg_image_control.visible = True
            else:
                page.client_storage.remove("bg_img_url")
                bg_image_control.visible = False
            page.close(bg_dialog)
            page.update()

        bg_dialog = ft.AlertDialog(
            title=ft.Text("🌸 Arka Plan Değiştir 🌸"),
            content=ft.Container(
                content=ft.Column([
                    ft.Text("Lütfen tatlı bir arka plan resminin internet linkini (URL) girin:"),
                    url_input
                ], tight=True),
                width=300
            ),
            actions=[
                ft.TextButton("Kaydet", on_click=save_bg_url),
                ft.TextButton("İptal", on_click=lambda _: page.close(bg_dialog))
            ]
        )
        page.open(bg_dialog)

    # --- ARKA PLAN GÖRSEL KATMANI ---
    saved_bg = page.client_storage.get("bg_img_url") if page.client_storage.contains_key("bg_img_url") else None
    bg_image_control = ft.Image(
        src=saved_bg if saved_bg else "",
        fit=ft.ImageFit.COVER,
        expand=True,
        visible=True if saved_bg else False
    )

    # --- BUTON STİLLERİ ---
    cute_button_style = ft.ButtonStyle(
        color=TEXT_MAIN,
        bgcolor={"": ACCENT_PINK, "hovered": ACCENT_HOVER},
        shape=ft.RoundedRectangleBorder(radius=10),
        side={"": ft.BorderSide(2, BORDER_COLOR)}
    )

    # --- UI DÜZENİ ---
    main_layout = ft.Container(
        padding=20,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Row([
                    ft.IconButton(
                        icon=ft.icons.IMAGE_ROUNDED,
                        icon_size=28,
                        icon_color=TEXT_MAIN,
                        bgcolor=ACCENT_PINK,
                        on_click=change_background,
                        tooltip="Arka Planı Değiştir"
                    )
                ], alignment=ft.MainAxisAlignment.END),
                
                header_text,
                progress_text,
                ft.Row([card_container], alignment=ft.MainAxisAlignment.CENTER),
                hint_text,
                
                # Kontrol Butonları
                ft.Row([
                    ft.ElevatedButton("⬅️ Önceki", style=cute_button_style, on_click=prev_card),
                    ft.ElevatedButton("🔄 Çevir", style=cute_button_style, on_click=flip_card),
                    ft.ElevatedButton("Sonraki ➡️", style=cute_button_style, on_click=next_card),
                ], alignment=ft.MainAxisAlignment.CENTER, wrap=True),
                
                ft.ElevatedButton("🗑️ Bu Kartı Sil", bgcolor="#FFA0A0", color=TEXT_MAIN, on_click=delete_card),
                
                ft.Divider(height=20, color=BORDER_COLOR),
                
                # Yeni Kart Ekleme Bölümü
                ft.Container(
                    bgcolor=CARD_FRONT,
                    padding=15,
                    border_radius=15,
                    border=ft.border.all(1, BORDER_COLOR),
                    content=ft.Column([
                        ft.Text("🎀 Yeni Kart Ekle 🎀", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                        entry_front,
                        entry_back,
                        ft.Center(
                            content=ft.ElevatedButton("✨ Deftere Ekle ✨", style=cute_button_style, on_click=add_card)
                        )
                    ], spacing=10)
                )
            ]
        )
    )

    # Katmanları Stack ile üst üste bindiriyoruz (Arka plan en altta, içerik üstte)
    page.add(
        ft.Stack([
            bg_image_control,
            main_layout
        ], expand=True)
    )

    # İlk kartı yükle
    update_card_ui()

ft.app(target=main)