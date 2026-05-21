# 7-bob. Class ichidagi static o‘zgaruvchi va metodlar. const metodlar va o‘zgarmas obyektlar.

Ushbu bobda C++ tilining `static` va `const` kalit so'zlari batafsil ko'rib chiqiladi. `static` a'zolar barcha obyektlarga umumiy bo'lgan resurslarni saqlash uchun xizmat qiladi, `const` esa ma'lumotlarning o'zgarmasligini kafolatlaydi va kutilmagan xatolarning oldini oladi.

---

## 1. Static tushunchasi — nima va nima uchun?

### 1.1. Muammo: har bir obyektning o'z nusxasi

Odatda, har bir obyekt o'zining alohida maydonlariga ega bo'ladi. Ammo ba'zan barcha obyektlarga umumiy bo'lgan bitta o'zgaruvchi kerak bo'ladi.

**Hayotiy misol:** Universitetdagi talabalar sonini saqlash uchun har bir `Talaba` obyektida alohida hisoblagich tutish mantiqsiz. Bu ma'lumot sinfning o'ziga tegishli — demak, u **static** bo'lishi lozim.

### 1.2. Static o'zgaruvchi xotirada qayerda joylashadi?

C++ dasturi xotirani uchta hududga ajratadi:
*   **Stack:** lokal o'zgaruvchilar saqlanadi; funksiya tugashi bilan yo'qoladi.
*   **Heap:** `new` orqali ajratilgan dinamik xotira; dasturchi tomonidan boshqariladi.
*   **Data Segment:** `static` o'zgaruvchilar aynan shu yerda joylashadi; dastur boshidan oxirigacha yashaydi.

> **💡 Eslatma:** Static o'zgaruvchi barcha obyektlar uchun **yagona manzilda** saqlanadi va dastur tugaguncha mavjud bo'ladi.

### 1.3. Static qachon ishlatiladi?
1.  **Umumiy holat boshqaruvi:** yaratilgan obyektlar soni, umumiy resurslar.
2.  **Singleton namunasi:** dastur davomida faqat bitta nusxada mavjud bo'ladigan sinf.
3.  **Yordamchi funksiyalar:** obyektsiz chaqiriladigan matematik yoki utilit metodlar.
4.  **Sinf darajasidagi konstantalar:** `static const` yoki `static constexpr` qiymatlar.

---

## 2. Static o'zgaruvchilar

### 2.1. E'lon va ta'rif qoidasi

Static o'zgaruvchi **sinf ichida e'lon** qilinadi, lekin **sinf tashqarisida ta'rif** beriladi:

```cpp
class Talaba {
    static int jami;        // e'lon (sinf ichida)
public:
    Talaba()  { ++jami; }
    ~Talaba() { --jami; }
    static int getJami() { return jami; }
};

int Talaba::jami = 0;       // ta'rif (sinf tashqarisida)
```

> **⚠️ Muhim qoida:** Ta'rif sinf ichida yozilsa, o'zgaruvchi ko'p marta yaratiladi (agar sarlavha fayli bir nechta joyda ulanganda) va kompilyatsiya xatosi beradi.

### 2.2. Amaliy misol: obyekt hisoblagich

```cpp
#include <iostream>
#include <string>
using namespace std;

class Talaba {
    string ism;
    static int jami;
public:
    Talaba(const string& i) : ism(i) { ++jami; }
    ~Talaba() { --jami; }
    static int getJami() { return jami; }
};

int Talaba::jami = 0;

int main() {
    { 
        Talaba a("Alisher"), b("Malika"), c("Jasur");
        cout << "Jami: " << Talaba::getJami() << endl; 
    } 
    cout << "Blokdan keyin: " << Talaba::getJami() << endl;
    return 0;
}
```

**🖥 Natija:**
```
Jami: 3
Blokdan keyin: 0
```

### 2.3. Static o'zgaruvchi qoidalari

| Qoida | Izoh |
| :--- | :--- |
| **Sinf ichida faqat e'lon** | `static int x;` — xotira hali ajratilmagan |
| **Sinf tashqarisida ta'rif** | `int ClassName::x = 0;` — bu majburiy |
| **Dastur davomida yashaydi** | Hech qachon yo'q qilinmaydi |
| **`::` orqali kirish** | `ClassName::variable` yoki `obj.variable` |
| **`this` ko'rsatkichi yo'q** | Hech qanday obyektga bog'liq emas |

---

## 3. Static metodlar

### 3.1. Static metod nima?

Static metodlar sinfning o'ziga tegishli bo'lib, hech qanday konkret obyektga bog'lanmaydi. Ularni sinf nomi orqali chaqirish mumkin.

**Asosiy cheklovlari:**
*   **`this` ko'rsatkichi yo'q.**
*   **Oddiy a'zolarga kira olmaydi** (chunki ular obyektga bog'liq).
*   **Faqat static a'zolar bilan ishlaydi.**

### 3.2. Amaliy misol: Singleton namunasi

**Singleton** — dastur davomida faqat bitta nusxada mavjud bo'ladigan sinf (masalan: konfiguratsiya).

```cpp
class Konfig {
    Konfig() = default; // Private konstruktor
    static Konfig* misol;
public:
    static Konfig* getInstance() {
        if (!misol) misol = new Konfig();
        return misol;
    }
};

Konfig* Konfig::misol = nullptr;
```

---

## 4. const metodlar

### 4.1. const metod nima?

`const` metod — bu sinf obyektini **o'zgartirmasligini kafolat beruvchi** metod.

```cpp
class Raqam {
    int qiymat;
public:
    int get() const { return qiymat; }   // OK: o'qiydi
    void set(int v) { qiymat = v; }      // ERROR if called on const object
};
```

### 4.2. const metodda nima mumkin, nima emas?

| Amal | Holati | Sababi |
| :--- | :--- | :--- |
| **A'zoni o'qish** | ✅ Mumkin | O'zgartirmaydi |
| **A'zoni o'zgartirish** | ❌ Taqiqlangan | const kafolatini buzadi |
| **Static a'zoni o'zgartirish** | ✅ Mumkin | Ular `this`ga bog'liq emas |
| **mutable a'zoni o'zgartirish**| ✅ Mumkin | `mutable` — maxsus istisno |

---

## 5. O'zgarmas (const) obyektlar

### 5.1. const obyekt nima?

`const` bilan yaratilgan obyektni umuman o'zgartirib bo'lmaydi. Bunday obyektda faqat `const` metodlarni chaqirish mumkin.

```cpp
const Tortburchak t(4.0, 6.0);
cout << t.yuza();        // ✅ yuza() — const
// t.kattalashtir(2);    // ❌ XATO!
```

### 5.2. const referens parametrlar

Professional C++ kodda katta obyektlar **const referens** orqali uzatiladi:
`void chiqar(const Tortburchak& t);`

> **🏆 Oltin qoida:** `const referens` = **Tezlik** (nusxa yo'q) + **Xavfsizlik** (o'zgartirish mumkin emas).

---

## 6. mutable kalit so'zi

`mutable` — `const` metod ichida ham o'zgarishiga ruxsat beriladigan maxsus kalit so'z. Odatda **kesh (cache)** yoki **statistika** uchun ishlatiladi.

**Amaliy misol:**
```cpp
class Doira {
    double radius;
    mutable double kesh = 0.0;
    mutable bool hisoblangan = false;
public:
    double yuza() const {
        if (!hisoblangan) {
            kesh = 3.14159 * radius * radius;
            hisoblangan = true;
        }
        return kesh;
    }
};
```

---

## 7. static const va constexpr

Sinf darajasidagi konstantalarni e'lon qilishning eng yaxshi usuli:

```cpp
class Matematik {
public:
    static const int MAKSIMUM = 1000;
    static constexpr double PI = 3.14159;
};
```

| Xususiyat | static const | static constexpr |
| :--- | :--- | :--- |
| **Hisoblash vaqti** | Runtime yoki Compile-time | Faqat Compile-time |
| **Tavsiya** | Eski kodlar uchun | ✅ Zamonaviy C++ uchun |

---

## 8. Mashqlar

1.  **📝 Mashq 1 (Oson):** `jami_nusxalar` static o'zgaruvchisiga ega `Hisoblagich` sinfini yarating. Konstruktor va destruktor orqali uning qiymatini boshqaring.
2.  **📝 Mashq 2 (O'rta):** `const` metodlar bilan 2D matritsa sinfini yozing.
3.  **📝 Mashq 3 (Qiyin):** `static` va `mutable` ni birgalikda qo'llab, veb-sahifa yuklovchi va natijani keshga saqlovchi mexanizmni amalga oshiring.
