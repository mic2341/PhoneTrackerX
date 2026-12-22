from kivy.app import App
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.utils import get_color_from_hex
import phonenumbers
import requests
from threading import Thread
from kivy.clock import Clock
from phonenumbers import geocoder, carrier, timezone

KV = r"""
#:import dp kivy.metrics.dp
<Root>:
    orientation: "vertical"
    padding: dp(22)
    spacing: dp(16)
    canvas.before:
        Color:
            rgba: 0.055, 0.07, 0.10, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: None
        height: dp(58)
        orientation: "vertical"
        spacing: dp(2)
        Label:
            text: "PhoneTrackerX"
            font_size: "25sp"
            bold: True
            color: 0.35, 0.78, 0.95, 1
            halign: "left"
            text_size: self.size
        Label:
            text: "OFFLINE PHONE NUMBER CHECKER"
            font_size: "10sp"
            color: 0.58, 0.65, 0.73, 1
            halign: "left"
            text_size: self.size

    Label:
        text: "Enter an international phone number"
        size_hint_y: None
        height: dp(28)
        color: 0.88, 0.91, 0.95, 1
        halign: "left"
        text_size: self.size

    TextInput:
        id: phone
        hint_text: "+61 412 345 678"
        multiline: False
        size_hint_y: None
        height: dp(52)
        padding: dp(14), dp(14)
        font_size: "18sp"
        foreground_color: 0.95, 0.97, 1, 1
        hint_text_color: 0.45, 0.50, 0.58, 1
        background_normal: ""
        background_active: ""
        background_color: 0.12, 0.15, 0.20, 1
        cursor_color: 0.35, 0.78, 0.95, 1

    Button:
        text: "CHECK NUMBER"
        size_hint_y: None
        height: dp(52)
        background_normal: ""
        background_color: 0.12, 0.55, 0.76, 1
        color: 1, 1, 1, 1
        bold: True
        on_release: root.check_number()

    Button:
        text: "LOOK UP MY PUBLIC IP"
        size_hint_y: None
        height: dp(48)
        background_normal: ""
        background_color: 0.20, 0.25, 0.32, 1
        color: 0.90, 0.94, 1, 1
        on_release: root.lookup_my_ip()

    BoxLayout:
        orientation: "vertical"
        padding: dp(16)
        spacing: dp(10)
        canvas.before:
            Color:
                rgba: 0.10, 0.13, 0.18, 1
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [dp(14)]

        Label:
            text: "RESULTS"
            size_hint_y: None
            height: dp(26)
            color: 0.35, 0.78, 0.95, 1
            bold: True
            halign: "left"
            text_size: self.size

        Label:
            text: root.result
            color: 0.88, 0.91, 0.95, 1
            font_size: "15sp"
            halign: "left"
            valign: "top"
            text_size: self.width, None
            markup: True

    Widget:

    Label:
        text: "Offline checks only • No GPS • No tracking links"
        size_hint_y: None
        height: dp(28)
        font_size: "11sp"
        color: 0.50, 0.58, 0.67, 1
"""

class Root(BoxLayout):
    result = StringProperty("Your results will appear here.")

    def lookup_my_ip(self):
        self.result = "Checking your current public IP address…"
        Thread(target=self._fetch_my_ip, daemon=True).start()

    def _fetch_my_ip(self):
        try:
            # This request is made only when the user taps the button.
            # It does not accept or look up someone else's IP address.
            response = requests.get("https://ipapi.co/json/", timeout=12)
            response.raise_for_status()
            data = response.json()
            ip = data.get("ip", "Not available")
            city = data.get("city") or "Not available"
            region = data.get("region") or "Not available"
            country = data.get("country_name") or "Not available"
            org = data.get("org") or "Not available"
            result = (
                "[b]Your public IP:[/b] " + str(ip) + "\\n"
                "[b]Approximate city:[/b] " + str(city) + "\\n"
                "[b]Region:[/b] " + str(region) + "\\n"
                "[b]Country:[/b] " + str(country) + "\\n"
                "[b]Network/ISP:[/b] " + str(org) + "\\n\\n"
                "[i]IP geolocation is approximate and may identify your ISP's "
                "network location, not your exact address.[/i]"
            )
        except Exception:
            result = "IP lookup failed. Check your internet connection and try again."
        Clock.schedule_once(lambda dt: setattr(self, "result", result))

    def check_number(self):
        raw = self.ids.phone.text.strip()
        if not raw:
            self.result = "[b]Enter a phone number first.[/b]"
            return
        try:
            number = phonenumbers.parse(raw, None)
            valid = phonenumbers.is_valid_number(number)
            possible = phonenumbers.is_possible_number(number)
            formatted = phonenumbers.format_number(
                number, phonenumbers.PhoneNumberFormat.INTERNATIONAL
            )
            region = geocoder.description_for_number(number, "en") or "Not available"
            carrier_name = carrier.name_for_number(number, "en") or "Not available"
            zones = timezone.time_zones_for_number(number)
            zone_text = ", ".join(zones) if zones else "Not available"
            self.result = (
                f"[b]Format:[/b] {formatted}\n"
                f"[b]Possible:[/b] {'Yes' if possible else 'No'}\n"
                f"[b]Valid numbering pattern:[/b] {'Yes' if valid else 'No'}\n"
                f"[b]Region description:[/b] {region}\n"
                f"[b]Carrier label:[/b] {carrier_name}\n"
                f"[b]Associated time zones:[/b] {zone_text}\n\n"
                "[i]These are numbering-plan details, not a person's live location. "
                "Carrier labels may be unavailable or outdated.[/i]"
            )
        except phonenumbers.NumberParseException as exc:
            self.result = f"[b]Could not parse number:[/b] {exc}\nUse international format, e.g. +61412345678."

class PhoneTrackerXApp(App):
    title = "PhoneTrackerX"

    def build(self):
        Builder.load_string(KV)
        return Root()

if __name__ == "__main__":
    PhoneTrackerXApp().run()
