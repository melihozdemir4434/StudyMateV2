# StudyMate: An Adaptive AI Study Assistant

Python, Streamlit ve Gemini ile yapılmış kişisel çalışma asistanı.

## Özellikler
- Kullanıcı hesabı, ders ve görev takibi
- Hedefe ve süreye göre AI çalışma planı; görev veya quiz sonucu değişince yeniden planlama
- Büyük konuları küçük görevlere bölme
- AI quiz, zayıf konu tespiti ve ilerleme grafikleri
- Zero-shot, few-shot, role-based, context-based ve chain-of-thought tarzı promptların karşılaştırılması

## Kurulum
1. `py -m pip install -r requirements.txt`
2. Aynı klasörde `.env` dosyası oluştur: `GEMINI_API_KEY=anahtarın`
3. `py -m streamlit run app.py`

## Sınırlılıklar
- AI cevapları hatalı olabilir.
- Prompt puanlamasını da Gemini yaptığı için puanlar tarafsız bir doğruluk ölçümü değildir.
- Veriler yerel `studymate.db` dosyasında tutulur.

`.env` ve `studymate.db` dosyalarını paylaşma.
