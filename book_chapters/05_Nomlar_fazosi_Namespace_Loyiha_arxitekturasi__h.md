# 5-bob. Nomlar fazosi (Namespace). Loyiha arxitekturasi (.h va .cpp).

C++ dasturlash tilida loyiha kattalashgan sayin, barcha kodni bitta faylga yozish usuli o'z samaradorligini yo'qota boshlaydi. Kodni mantiqiy bo'laklarga — **modullarga** ajratish zamonaviy dasturlashning eng muhim tamoyillaridan biridir. 

Bu jarayon C++ da asosan **sarlavha fayllari (.h)** va **manba fayllari (.cpp)** orqali amalga oshiriladi. Shuningdek, turli modullar bir-biri bilan to'qnashmasligi uchun **nomlar fazosi (namespace)** mexanizmi qo'llaniladi. Ushbu bobda biz kodni modullarga ajratish, loyiha arxitekturasi va nomlar fazosi tushunchalarini batafsil ko'rib chiqamiz.

---

## 1. Nima uchun kodni bo'lish kerak?

### 1.1. Muammo: hamma narsa bitta faylda

Tasavvur qiling, sizda katta bir kutubxona bor. Agar hamma kitoblar bitta katta zalda aralash yotgan bo'lsa, kerakli kitobni topish azobga aylanadi. Dasturlashda ham xuddi shunday: agar barcha kodlarni faqat bitta `main.cpp` faylga yozsak, loyiha kattalashgan sayin uni boshqarish deyarli imkonsiz bo'lib qoladi.

**Bitta faylda ishlashning kamchiliklari:**
*   **O'qish qiyinligi:** Minglab qatorlik faylda kerakli funksiyani topish qiyin.
*   **Jamoaviy ishlash:** Bir nechta dasturchi bitta faylda bir vaqtda ishlasa, doimo to'qnashuvlar (merge conflict) yuzaga keladi.
*   **Kompilyatsiya sekinligi:** Bitta belgini o'zgartirsangiz ham, butun loyiha qaytadan kompilyatsiya qilinadi.

### 1.2. Modullarga ajratish nima?

**Modullarga ajratish (Modularization)** — bu dasturni mantiqiy bo'laklarga (fayllarga) bo'lib chiqishdir. Har bir modul o'ziga tegishli vazifani bajaradi.

**Afzalliklari:**
*   **Tartib va tuzilma:** Har bir fayl aniq bir vazifaga javob beradi.
*   **Qayta foydalanish:** Yozilgan modulni boshqa loyihalarda ishlatish mumkin.
*   **Tez kompilyatsiya:** Faqat o'zgartirilgan fayl qayta kompilyatsiya qilinadi.

### 1.3. C++ da modullashtirish tizimi

| Fayl turi | Kengaytmasi | O'xshatma | Vazifasi |
| :--- | :--- | :--- | :--- |
| **Sarlavha (Header)** | `.h` yoki `.hpp` | Mundarija | **Deklaratsiya** — nima borligini e'lon qilish |
| **Manba (Source)** | `.cpp` | Kitob matni | **Realizatsiya** — qanday ishlashini yozish |

---

## 2. Sarlavha va manba fayllari

### 2.1. Sarlavha fayli (.h) — “Nima bor?”

Sarlavha faylida quyidagilar yoziladi:
*   Funksiya prototiplari.
*   Sinf deklaratsiyalari.
*   Konstantalar va makroslar.

> **⚠️ Diqqat:** Sarlavha faylida odatda funksiya tanasi (mantiqi) yozilmaydi.

### 2.2. Manba fayli (.cpp) — “Qanday ishlaydi?”

Manba faylida sarlavha faylida va'da berilgan funksiyalarning **ichki mantiqi** yoziladi.

### 2.3. Amaliy misol: Matematik amallar moduli

**1. `math_utils.h` — Deklaratsiya:**
```cpp
#pragma once  // Header guard

int qoshish(int a, int b);
int ayirish(int a, int b);
```

**2. `math_utils.cpp` — Realizatsiya:**
```cpp
#include "math_utils.h"

int qoshish(int a, int b) {
    return a + b;
}

int ayirish(int a, int b) {
    return a - b;
}
```

**3. `main.cpp` — Foydalanish:**
```cpp
#include <iostream>
#include "math_utils.h"

int main() {
    std::cout << "Yig'indi: " << qoshish(10, 5) << std::endl;
    return 0;
}
```

**🖥 Natija:**
```
Yig'indi: 15
```

---

## 3. Header Guard — Sarlavha himoyasi

### 3.1. Muammo: takroriy ulash

Agar bitta sarlavha fayli bir nechta joyda ulanganda, kompilyator uni qayta-qayta o'qiydi va "nomlar takrorlandi" degan xato beradi.

### 3.2. Zamonaviy usul: `#pragma once`

`#pragma once` — kompilyatorga “ushbu faylni butun loyiha davomida faqat bir marta o'qi” deb buyruq beradi.

```cpp
#pragma once
// Kodlar bu yerda...
```

> **💡 Maslahat:** Bugungi kunda `#pragma once` standart amaliyotga aylangan va barcha zamonaviy loyihalarda foydalaniladi.

---

## 4. Sinflarni modullarga ajratish

### 4.1. Sinf deklaratsiyasi (.h)
```cpp
#pragma once
#include <string>

class Talaba {
private:
    std::string ism;
public:
    Talaba(std::string ism_k);
    void malumotniChiqar();
};
```

### 4.2. Sinf realizatsiyasi (.cpp)
Metodlar oldidan `SinfNomi::` (Scope resolution) qo'shish shart.
```cpp
#include "Talaba.h"
#include <iostream>

Talaba::Talaba(std::string ism_k) : ism(ism_k) {}

void Talaba::malumotniChiqar() {
    std::cout << "Talaba: " << ism << std::endl;
}
```

---

## 5. Nomlar fazosi (Namespace)

### 5.1. Muammo: nomlar to'qnashuvi

Turli kutubxonalarda bir xil nomli funksiyalar bo'lishi mumkin. Masalan, `Square::calculate()` va `Circle::calculate()`.

### 5.2. Namespace yaratish
```cpp
namespace Geometriya {
    double yuzaniHisobla(double a) { return a * a; }
}

// Foydalanish:
double yuzi = Geometriya::yuzaniHisobla(5.0);
```

### 5.3. `using` direktivasi
*   `using namespace std;` — Butun boshli guruhni ochish (H faylda ishlatish taqiqlanadi!).
*   `using std::cout;` — Faqat kerakli elementni ochish.
*   `std::cout` — To'liq nom bilan murojaat qilish (eng xavfsiz yo'l).

---

## 6. Loyiha fayllari tuzilishi

Professional loyiha tuzilmasi odatda quyidagicha bo'ladi:
```
Loyiha/
├── include/          # Sarlavha fayllari (.h)
├── src/              # Manba fayllari (.cpp)
└── main.cpp          # Kirish nuqtasi
```

---

## 7. Xulosa va tavsiyalar

### 7.1. Eng ko'p yo'l qo'yiladigan xatolar
1.  **Nuqtali vergul:** Sinf deklaratsiyasidan keyin `};` ni unutish.
2.  **`::` operatori:** `.cpp` faylida `SinfNomi::` ni tashlab ketish.
3.  **`.h` faylda `using namespace std;`:** Bu boshqa fayllarda kutilmagan nomlar to'qnashuviga olib keladi.

### 7.2. Mustaqil mashq
`Kitob` sinfini modullarga ajrating (`Kitob.h`, `Kitob.cpp`). Barchasini `Kutubxona` namespace ichiga joylashtiring va `main.cpp` da foydalanib ko'ring.
