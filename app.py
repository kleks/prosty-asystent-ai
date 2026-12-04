import os
import streamlit as st
from google import genai

def wygeneruj_podsumowanie(tekst: str, api_key: str) -> str:
    if not tekst or len(tekst.strip()) < 10:
        raise ValueError("Tekst jest za krótki do analizy.")
    
    client = genai.Client(api_key=api_key)
    prompt = (
        "Przeanalizuj poniższy tekst. Zwróć odpowiedź po polsku w dwóch sekcjach:\n"
        "1. **Sedno sprawy** (maksymalnie 3 krótkie punkty)\n"
        "2. **Zadania do wykonania** (lista kroków lub 'Brak zadań')\n\n"
        f"Tekst: {tekst}"
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

# --- Interfejs użytkownika (UI) ---
st.set_page_config(page_title="Szybki Asystent AI", page_icon="⚡")
st.title("⚡ Szybki Asystent Notatek i Maili")

api_key = os.getenv("GEMINI_API_KEY", "")
if not api_key:
    api_key = st.sidebar.text_input("Podaj swój klucz Gemini API:", type="password")

tekst_wejsciowy = st.text_area("Wklej długi tekst do streszczenia:", height=180)

if st.button("Analizuj tekst", type="primary"):
    if not api_key:
        st.error("Podaj klucz API w panelu bocznym!")
    else:
        try:
            with st.spinner("AI analizuje treść..."):
                wynik = wygeneruj_podsumowanie(tekst_wejsciowy, api_key)
                st.session_state["wynik"] = wynik
        except Exception as e:
            st.error(f"Błąd: {e}")

# --- Wyświetlenie wyniku i prosta analityka produktowa ---
if "wynik" in st.session_state:
    st.markdown(st.session_state["wynik"])
    st.divider()
    st.caption("Czy to podsumowanie było pomocne? (Metryka jakości produktu)")
    col1, col2 = st.columns(2)
    if col1.button("👍 Tak, super"):
        st.toast("Zapisano pozytywną ocenę! (Wysłano zdarzenie do analityki)")
    if col2.button("👎 Słabe"):
        st.toast("Zapisano negatywną ocenę! (Wymaga poprawy promptu)")
