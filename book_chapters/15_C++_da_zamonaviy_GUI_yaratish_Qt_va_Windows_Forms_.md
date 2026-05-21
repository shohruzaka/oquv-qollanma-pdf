# 15-bob. C++ da zamonaviy GUI yaratish. Qt va Windows Forms.

C++ dasturlash tilida **grafik foydalanuvchi interfeysi (GUI)** yaratish — bu dasturiy ta'minotni foydalanuvchilarga qulay va vizual tarzda taqdim etishning asosiy usullaridan biridir. Ushbu bobda biz C++ da GUI yaratishning ikki asosiy texnologiyasi — **Qt freymvorki** va **Windows Forms (C++/CLI)** ni ko'rib chiqamiz.

---

## 1. GUI dasturlashga kirish

### 1.1. GUI nima?

**GUI (Graphical User Interface)** — bu foydalanuvchi dastur bilan oynalar, tugmalar va menyular orqali muloqot qiladigan interfeys turi. 

### 1.2. C++ da GUI yaratish vositalari

| Vosita | Platforma | Xususiyati |
| :--- | :--- | :--- |
| **Qt** | Windows, Mac, Linux, Mobile | Eng mashhur, kross-platform |
| **wxWidgets** | Windows, Mac, Linux | Native ko'rinish |
| **Windows Forms** | Faqat Windows | .NET platformasi |

---

## 2. Qt freymvorkiga kirish

Qt — bu dunyodagi eng kuchli kross-platform freymvorklardan biri bo'lib, bitta kod bazasi bilan barcha operatsion tizimlar uchun ilova yaratish imkonini beradi.

### 2.1. Signal va Slot mexanizmi — Qt ning yuragi

Bu mexanizm ob'yektlar o'rtasidagi aloqani boshqaradi:
*   **Signal** — biror hodisa sodir bo'lganda (masalan, tugma bosilganda) chiqariladigan xabar.
*   **Slot** — signalga javoban chaqiriladigan funksiya.

```cpp
// Zamonaviy sintaksis (C++11)
connect(button, &QPushButton::clicked, this, &MainWindow::handleButtonClick);
```

### 2.2. Birinchi Qt dasturi

```cpp
#include <QApplication>
#include <QLabel>

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);

    QLabel label("Salom, Qt!");
    label.resize(200, 100);
    label.show();

    return app.exec(); // Hodisalar davrini (Event Loop) boshlash
}
```

---

## 3. Qt Widgets — Asosiy elementlar

*   **`QPushButton`**: Oddiy tugma.
*   **`QLineEdit`**: Bir qatorli matn kiritish maydoni.
*   **`QLabel`**: Matn yoki rasm ko'rsatish yorlig'i.
*   **`QTableWidget`**: Ma'lumotlarni jadval ko'rinishida ko'rsatish.

---

## 4. Layout (Joylashtirish) tizimlari

Oyna o'lchami o'zgarganda elementlar buzilib ketmasligi uchun **Layout**lardan foydalaniladi:
*   **`QVBoxLayout`**: Vertikal joylashtirish.
*   **`QHBoxLayout`**: Gorizontal joylashtirish.
*   **`QGridLayout`**: To'r (setka) ko'rinishida joylashtirish.

---

## 5. Xotira boshqaruvi: Parent-Child ierarxiyasi

Qt da ob'yektga "ota" (parent) berilsa, ota o'chirilganda uning barcha "bolalari" ham avtomatik o'chiriladi. Bu xotira sizib chiqishini (memory leak) oldini oladi.

```cpp
QPushButton *btn = new QPushButton("Bos", parentWidget); // btn avtomatik boshqariladi
```

---

## 6. Windows Forms (C++/CLI)

Bu freymvork faqat Windows platformasida .NET texnologiyasi orqali ishlaydi.

```cpp
// C++/CLI orqali tugma yaratish
Button^ tugma = gcnew Button();
tugma->Text = L"Bosing";
```

---

## 7. Amaliy loyiha — Talabalar boshqaruv tizimi

Ushbu bobning amaliy qismida biz `QTableWidget` yordamida talabalar ro'yxatini qo'shish, o'chirish va qidirish imkonini beruvchi to'liq ilova yaratishni o'rganamiz. (To'liq kod master faylning texnik qismida keltirilgan).

---

## 8. Xulosa va tavsiyalar

### 8.1. Eng ko'p yo'l qo'yiladigan xatolar
1.  **`Q_OBJECT`**: Signal-slot ishlamayotgan bo'lsa, sinf ichida ushbu makros borligini tekshiring.
2.  **Bloklash**: Og'ir hisob-kitoblarni asosiy oqimda (UI thread) bajarmang, aks holda interfeys "muzlab" qoladi.

### 8.2. Mustaqil mashqlar
1.  **📝 Mashq (Oson):** Foydalanuvchi ismini so'rab, unga salom beruvchi oyna yarating.
2.  **📝 Mashq (O'rta):** Oddiy kalkulyator (qo'shish va ayirish) ilovasini yarating.
3.  **📝 Mashq (Qiyin):** Ma'lumotlarni JSON faylga saqlaydigan vazifalar ro'yxati (To-Do List) ilovasini yarating.
