# 13-bob. Ketma-ket konteynerlar: std::vector, std::list, std::deque

C++ standart kutubxonasining eng muhim qismlaridan biri — **STL (Standard Template Library)** konteynerlaridir. Konteynerlar ma'lumotlarni xotirada saqlash va boshqarish uchun mo'ljallangan shablon sinflaridir. 

Ushbu bobda biz uchta asosiy **ketma-ket konteyner** — `std::vector`, `std::list` va `std::deque` ning ichki tuzilishini, xotiradagi joylashuvini va ishlash tezligi farqlarini batafsil ko'rib chiqamiz.

---

## 1. Ketma-ket konteynerlarga kirish

### 1.1. Konteyner nima?

Dasturlashda **konteyner** — bu bir nechta ma'lumotlarni bitta obyekt ichida tartibli saqlash imkonini beradigan ma'lumotlar tuzilmasidir.

### 1.2. Uchta asosiy ketma-ket konteyner

| Konteyner | Ichki tuzilishi | Asosiy xususiyati |
| :--- | :--- | :--- |
| **`std::vector`** | Dinamik massiv | Tez murojaat, oxirga tez qo'shish |
| **`std::list`** | Ikki tomonlama bog'langan ro'yxat | Istalgan joyga tez qo'shish/o'chirish |
| **`std::deque`** | Blokli dinamik massiv | Ikkala uchdan tez qo'shish |

> **💡 Maslahat:**
> Odatdagi holatlarda `vector` (90% hollarda eng to'g'ri tanlov) dan boshlang. Agar boshiga tez-tez qo'shish kerak bo'lsa `deque`, o'rtaga tez-tez qo'shish kerak bo'lsa `list` ni tanlang.

---

## 2. `std::vector` — Dinamik massiv

`std::vector` — bu hajmini dastur ishlash vaqtida avtomatik o'zgartira oladigan dinamik massivdir.

### 2.1. Xotirada joylashuvi: uzluksiz xotira bloki

`vector` ning barcha elementlari xotirada **uzluksiz (contiguous)** joylashadi.

```text
Uzluksiz xotira bloki
┌────┬────┬────┬────┬────┬────┬────┐
│ 10 │ 20 │ 30 │ 40 │ 50 │    │    │
└────┴────┴────┴────┴────┴────┴────┘
↑                        ↑         ↑
begin()                  size=5   capacity=7
```

### 2.2. `size()` va `capacity()` farqi

*   **`size()`** — vektor ichida hozirda mavjud elementlar soni.
*   **`capacity()`** — qo'shimcha xotira ajratmasdan sig'adigan elementlar soni.

> **⚠️ Muhim qoida:**
> Qachonki `size == capacity` bo'lganda yangi element qo'shilsa, **Reallocation** (xotirani qayta ajratish) sodir bo'ladi. Bu jarayonda barcha elementlar yangi joyga ko'chiriladi, bu esa vaqt talab qiladi.

---

## 3. `std::list` — Bog'langan ro'yxat

`std::list` elementlari xotirada tarqoq joylashadi va bir-biri bilan ko'rsatkichlar orqali bog'lanadi.

### 3.1. Xotira modeli

```text
┌─────────┐    ┌─────────┐    ┌─────────┐
│ prev: ∅ │    │ prev: ──┼───→│ prev: ──┼───→
│ data: 10│←───┼─next    │←───┼─next    │
│ next: ──┼───→│ data: 20│    │ data: 30│
└─────────┘    └─────────┘    └─────────┘
 (0x1A00)       (0x2F40)       (0x8B20)
```

**Afzalligi:** O'rtaga yoki boshiga element qo'shish O(1) vaqt oladi.
**Kamchiligi:** Elementga indeks orqali murojaat qilib bo'lmaydi (`v[i]` ishlamaydi).

---

## 4. `std::deque` — Ikki tomonlama navbat

`std::deque` (Double-Ended Queue) ikkala uchidan O(1) vaqtda qo'shish/o'chirish imkonini beradi.

### 4.1. Blokli tuzilma

```text
Markaziy xarita (Map)
┌─────┬─────┬─────┐
│ ptr │ ptr │ ptr │
└──┼──┴──┼──┴──┼──┘
   ↓     ↓     ↓
┌────┐ ┌────┐ ┌────┐
│ 10 │ │ 30 │ │ 50 │
│ 20 │ │ 40 │ │    │
└────┘ └────┘ └────┘
```

---

## 5. Ishlash tezligi farqlari (Big-O)

| Operatsiya | vector | list | deque |
| :--- | :--- | :--- | :--- |
| **Tasodifiy murojaat `[i]`** | O(1) | O(n) | O(1) |
| **Boshiga qo'shish** | O(n) | O(1) | O(1) |
| **Oxirga qo'shish** | O(1)* | O(1) | O(1) |
| **Kesh samadorligi** | Eng yaxshi | Eng yomon | Yaxshi |

---

## 6. Amaliy loyiha — Talabalar ro'yxati

```cpp
#include <iostream>
#include <vector>
#include <list>
#include <string>
#include <algorithm>

struct Talaba {
    string ism;
    double gpa;
};

int main() {
    // VECTOR: GPA bo'yicha saralash uchun qulay
    vector<Talaba> v = {{"Ali", 3.8}, {"Vali", 3.5}, {"Sami", 4.0}};
    sort(v.begin(), v.end(), [](const Talaba &a, const Talaba &b) {
        return a.gpa > b.gpa;
    });

    // LIST: O'rtaga tez qo'shish uchun qulay
    list<Talaba> l = {{"Ali", 3.8}, {"Vali", 3.5}};
    l.push_front({"Nodira", 3.9});

    cout << "Vektor birinchi: " << v[0].ism << endl;
    cout << "List birinchi: " << l.front().ism << endl;
    return 0;
}
```

**🖥 Natija:**
```
Vektor birinchi: Sami
List birinchi: Nodira
```

---

## 7. Xulosa va topshiriqlar

1.  **📝 Mashq (Oson):** `vector<int>` yarating, 10 ta son qo'shing va saralang.
2.  **📝 Mashq (O'rta):** `list<string>` yordamida "Undo" tarixi tizimini yarating.
3.  **📝 Mashq (Qiyin):** `deque<int>` yordamida harakatlanuvchi oyna (sliding window) maksimalini toping.
