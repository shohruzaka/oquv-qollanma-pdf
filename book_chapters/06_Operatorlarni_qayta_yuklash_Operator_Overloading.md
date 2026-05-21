# 6-bob. Operatorlarni qayta yuklash (Operator Overloading)

C++ dasturlash tilida kompilyator faqat asosiy tiplar (`int`, `float`, `double`, `char`) ustida qanday amal bajarishni "biladi". Masalan, `5 + 10` deganda u protsessorga "qo'shish" buyrug'ini berishni tushunadi. 

Lekin siz yaratgan sinf (class) yoki struktura (struct) — bu murakkab tuzilma bo'lib, kompilyator ikki "Talaba" ni yoki ikki "Koordinata" ni qo'shish deganda nima qilish kerakligini avtomat ravishda bilmaydi. **Operatorlarni qayta yuklash (Operator Overloading)** — bu kompilyatorga "Mening sinfim uchun `+` belgisi ishlatilganda aynan mana shu mantiqiy funksiyani ishga tushir" deb o'rgatish mexanizmidir.

---

## 1. Operatorlarni qayta yuklash tushunchasi

### 1.1. Muammo: sinflar ustida amallar

Oddiy sonlar ustida amallar bajarish juda oson:
```cpp
int a = 10, b = 5;
int c = a + b;     // 15 — kompilyator buni tushunadi
bool d = (a == b); // false — buni ham tushunadi
```

Lekin o'zimiz yaratgan sinf bilan shunday qilsak, kompilyator xato beradi:
```cpp
class Point {
public:
    int x, y;
    Point(int xVal, int yVal) : x(xVal), y(yVal) {}
};

int main() {
    Point p1(10, 20);
    Point p2(5, 15);

    // Point p3 = p1 + p2;  // ❌ XATO! Kompilyator buni tushunmaydi
}
```

### 1.2. Yechim: operatorni qayta yuklash

**Operatorlarni qayta yuklash** — bu mavjud operatorlarga (`+`, `-`, `==`, `<<` va boshqalar) o'z sinflarimiz uchun yangi ma'no berish imkoniyatidir.

```cpp
#include <iostream>

class Point {
public:
    int x, y;

    Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}

    // + operatorini qayta yuklash
    Point operator+(const Point& obj) {
        Point yangiNuqta;
        yangiNuqta.x = this->x + obj.x;
        yangiNuqta.y = this->y + obj.y;
        return yangiNuqta;
    }

    void chopEtish() {
        std::cout << "(" << x << ", " << y << ")" << std::endl;
    }
};

int main() {
    Point p1(10, 20);
    Point p2(5, 15);

    Point p3 = p1 + p2;  // ✅ Endi ishlaydi!

    std::cout << "Natija: ";
    p3.chopEtish();  
    return 0;
}
```

**🖥 Natija:**
```
Natija: (15, 35)
```

### 1.3. Orqa fonda nima sodir bo'ladi?

`p3 = p1 + p2;` yozganimizda, kompilyator orqa fonda quyidagi funksiyani chaqiradi:
`p3 = p1.operator+(p2);`

Bu yerda:
*   `p1` — funksiyani chaqirayotgan obyekt (`this` orqali).
*   `+` — funksiya nomi (`operator+`).
*   `p2` — argument sifatida berilayotgan obyekt.

---

## 2. Sintaksis va asosiy qoidalar

### 2.1. Umumiy sintaksis

```cpp
Qaytaruvchi_Tur operatorBelgi (Argumentlar) {
    // Amallar mantiqi
}
```

### 2.2. Qayta yuklanishi mumkin bo'lgan operatorlar

C++ da faqat tilda mavjud bo'lgan operatorlarni qayta yuklash mumkin.

**Qayta yuklanishi MUMKIN bo'lganlar:**
`+` `-` `*` `/` `%` `^` `&` `|` `~` `!` `=` `<` `>` `+=` `-=` `*=` `/=` `%=` `^=` `&=` `|=` `<<` `>>` `<<=` `>>=` `==` `!=` `<=` `>=` `&&` `||` `++` `--` `[]` `()` `->` `new` `delete`

**Qayta yuklanishi MUMKIN BO'LMAGANlar:**
`::` (scope resolution), `.` (a'zo murojaat), `.*` (a'zo ko'rsatkich murojaat), `?:` (shartli operator), `sizeof`, `typeid`

> **⚠️ Muhim qoida:**
> 1. Yangi belgilar (`@`, `$`) qo'shib bo'lmaydi.
> 2. Operandlar sonini o'zgartirib bo'lmaydi (`+` har doim 2 ta operandli).
> 3. Ustuvorlik tartibini (priority) o'zgartirib bo'lmaydi.

---

## 3. Member vs Global funksiya

### 3.1. Qachon global funksiya kerak?

Agar operatorning **chap tomoni** sizning sinfingiz bo'lmasa, global funksiya kerak bo'ladi. Masalan, `10 + p1` holatida `10` (int) ichida `operator+` yo'q.

```cpp
#include <iostream>

class Point {
private:
    int x, y;
public:
    Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}

    void show() { std::cout << "(" << x << ", " << y << ")\n"; }

    // Friend e'loni (private maydonlarga kirish uchun)
    friend Point operator+(int son, const Point& obj);
};

// GLOBAL FUNCTION: int + Point
Point operator+(int son, const Point& obj) {
    return Point(son + obj.x, son + obj.y);
}

int main() {
    Point p1(5, 5);
    Point p2 = 10 + p1;
    p2.show();
    return 0;
}
```

**🖥 Natija:**
```
(15, 15)
```

---

## 4. `<<` va `>>` operatorlari (Oqimlar)

O'zimiz yaratgan obyektni `cout` orqali chiqarish uchun `<<` operatorini doimo **global** funksiya sifatida yuklaymiz.

```cpp
#include <iostream>

class Point {
private:
    int x, y;
public:
    Point(int xVal = 0, int yVal = 0) : x(xVal), y(yVal) {}

    friend std::ostream& operator<<(std::ostream& os, const Point& obj);
};

std::ostream& operator<<(std::ostream& os, const Point& obj) {
    os << "Point(" << obj.x << ", " << obj.y << ")";
    return os; // Zanjir (chain) uchun
}

int main() {
    Point p1(10, 20);
    std::cout << "Natija: " << p1 << std::endl;
    return 0;
}
```

**🖥 Natija:**
```
Natija: Point(10, 20)
```

---

## 5. O'zlashtirish operatori (`=`) va Nusxalash

### 5.1. Muammo: Shallow Copy (Yuzaki nusxa)

Dinamik xotira (`new`) ishlatilganda, standart `=` operatori faqat ko'rsatkichni nusxalaydi. Bu ikki obyekt bitta joyga ishora qilishiga va xatolarga olib keladi.

### 5.2. Yechim: Deep Copy (Chuqur nusxa)

```cpp
class Massiv {
    int* data;
    int hajm;
public:
    Massiv(int n) : hajm(n) { data = new int[n]; }
    ~Massiv() { delete[] data; }

    // O'zlashtirish operatori (Deep Copy)
    Massiv& operator=(const Massiv& boshqa) {
        if (this == &boshqa) return *this; // O'ziga o'zini tekshirish

        delete[] data; // Eski xotirani o'chirish
        hajm = boshqa.hajm;
        data = new int[hajm]; // Yangi xotira
        for (int i = 0; i < hajm; i++) data[i] = boshqa.data[i];

        return *this;
    }
};
```

---

## 6. Inkrement va dekrement (`++`, `--`)

Prefiks va postfiks turlarini ajratish uchun postfiksga bo'sh `int` parametri qo'shiladi.

```cpp
class Counter {
    int qiymat;
public:
    Counter(int v = 0) : qiymat(v) {}

    // PREFIKS: ++c
    Counter& operator++() {
        ++qiymat;
        return *this;
    }

    // POSTFIKS: c++
    Counter operator++(int) {
        Counter eski = *this;
        ++qiymat;
        return eski;
    }
};
```

---

## 7. Amaliy loyiha — Kasrlar (Fraction) sinfi

Matematik kasrlar (`1/2`, `3/4`) bilan ishlovchi to'liq sinf namunasi:

```cpp
#include <iostream>
using namespace std;

class Fraction {
    int surat, maxraj;

    void qisqartir() {
        int a = abs(surat), b = abs(maxraj);
        while (b) { int t = b; b = a % b; a = t; }
        surat /= a; maxraj /= a;
    }

public:
    Fraction(int s = 0, int m = 1) : surat(s), maxraj(m) {
        if (maxraj == 0) throw invalid_argument("Maxraj 0!");
        qisqartir();
    }

    Fraction operator+(const Fraction& f) const {
        return Fraction(surat * f.maxraj + f.surat * maxraj, maxraj * f.maxraj);
    }

    friend ostream& operator<<(ostream& os, const Fraction& f) {
        os << f.surat << "/" << f.maxraj;
        return os;
    }
};

int main() {
    Fraction a(1, 2), b(1, 3);
    cout << a << " + " << b << " = " << (a + b) << endl;
    return 0;
}
```

**🖥 Natija:**
```
1/2 + 1/3 = 5/6
```

---

## 8. Xulosa jadvali

| Operator | Qaytarish turi | Joylashuvi |
| :--- | :--- | :--- |
| `+`, `-`, `*` | Yangi obyekt | Member / Global |
| `+=`, `-=` | `SinfNomi&` | Member |
| `==`, `!=` | `bool` | Member |
| `=`, `[]`, `()` | Referens/Obyekt | Faqat Member |
| `<<`, `>>` | Oqim referensi | Faqat Global |

> **🏆 Oltin qoida:** Operatorlarni qayta yuklayotganda mantiqni o'zgartirmang. `+` har doim mantiqan qo'shish amalini bajarishi kerak.
