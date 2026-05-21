# 3-bob. Obyektga yo‘naltirilgan dasturlash tushunchasi. Konstruktor va destruktor.

## 1. Obyektga Yo'naltirilgan Dasturlash (OOP) falsafasi

### 1.1. OOP nima va u nima uchun kerak?

Dasturlashni o'rganishni boshlaganingizda, odatda kodni yuqoridan pastga qarab qadamma-qadam bajariladigan buyruqlar ketma-ketligi sifatida yozasiz. Bunga **Protsedurali dasturlash** deyiladi. 

Aynan loyihalar kattalashgani sari ma'lumotlar va funksiyalarni alohida boshqarish qiyinlashib ketadi. Shu muammoni hal qilish uchun **Obyektga Yo'naltirilgan Dasturlash (OOP)** yuzaga kelgan. OOP — bu shunchaki yangi kod yozish usuli emas, balki muammoga butunlay yangicha qarash falsafasidir.

**Protsedurali dasturlashdan asosiy farqi:**
*   **Protsedurali dasturlashda:** "Dastur nima ish qilishi kerak?" degan savol birinchi o'rinda turadi.
*   **OOP da:** "Dastur qanday obyektlar ustida ishlaydi va ular bir-biri bilan qanday aloqa qiladi?" degan savol muhimroq.

### 1.2. Sinf (Class) va Obyekt (Object) tushunchalari

**Sinf (Class) — bu Qolip (Chizma)**  
Sinf bu — xuddi biror mahsulotning chizmasi yoki qolipi. U xotiradan joy egallamaydi.

**Obyekt (Object) — bu nusxa (haqiqiy mahsulot)**  
Obyekt — bu sinf asosida yaratilgan haqiqiy nusxa. U kompyuter xotirasidan aniq joy egallaydi.

```cpp
class Person {
    // sinf komponentlari
};

int main() {
    Person person; // Obyekt yaratish
}
```

### 1.3. Sinf a'zolari: atributlar va metodlar

Keling, talabalar ro'yxatini yurituvchi dastur misolida ko'rib chiqamiz.

```cpp
#include <iostream>
#include <string>

using namespace std;

// 1. Sinf (Qolip) yaratish
class Talaba {
public: // Ruxsat berish modifikatori
    
    // Atributlar (Obyektning xususiyatlari)
    string ism;
    int yosh;
    double ball;

    // Metodlar (Obyektning xatti-harakatlari)
    void salomlashish() {
        cout << "Salom, mening ismim " << ism << " va men " << yosh << " yoshdaman." << endl;
    }
};

int main() {
    // 2. Obyekt yaratish
    Talaba talaba1; 
    talaba1.ism = "Aziz";
    talaba1.yosh = 20;
    talaba1.ball = 85.5;

    Talaba talaba2;
    talaba2.ism = "Malika";
    talaba2.yosh = 19;

    talaba1.salomlashish();
    talaba2.salomlashish();

    return 0;
}
```

**🖥 Natija:**
```
Salom, mening ismim Aziz va men 20 yoshdaman.
Salom, mening ismim Malika va men 19 yoshdaman.
```

---

## 2. Obyektning hayot sikli: Konstruktor va Destruktor

### 2.1. Konstruktor nima?

**Konstruktor** — bu obyekt yaratilayotgan vaqtda avtomatik ravishda ishga tushadigan maxsus funksiyadir.

| Xususiyat | Konstruktor | Oddiy funksiya (Metod) |
| :--- | :--- | :--- |
| **Nomi** | Klass nomi bilan bir xil | Ixtiyoriy nom |
| **Qaytaruvchi turi** | Yo'q (hatto void ham emas) | Albatta bo'lishi shart |
| **Chaqirilishi** | Avtomatik (yaratilganda) | Qo'lda (`obj.func()`) |

```cpp
class Robot {
public:
    string name;

    Robot() {
        name = "Noma'lum Robot";
        cout << "Konstruktor ishladi! Robot yaratildi." << endl;
    }
};
```

### 2.2. Default (standart) konstruktor

Agar siz klass ichida umuman konstruktor yozmasangiz, kompilyator siz uchun bo'sh konstruktor yaratib beradi. Ammo bitta bo'lsa ham parametrli konstruktor yozsangiz, kompilyator yordam berishni to'xtatadi.

> **💡 Maslahat:** Agar parametrli konstruktor yozsangiz-u, lekin obyektni bo'sh yaratmoqchi bo'lsangiz (`Telefon t2;`), xatolik yuz beradi. Buning oldini olish uchun bo'sh konstruktorni ham o'zingiz yozishingiz kerak.

### 2.3. Initializer list (initsializatsiya ro'yxati)

C++ da har doim Initializer list usuli tavsiya etiladi, chunki u tezroq va `const` o'zgaruvchilar uchun yagona yo'ldir.

```cpp
// Tavsiya etilgan usul:
Student(string n, int a) : name(n), age(a) {
    // Tanasi bo'sh qolishi mumkin
}
```

### 2.4. `this` ko'rsatkichi

`this` — obyektning o'z-o'ziga murojaat qilish usuli.

```cpp
Talaba(string ism, int yosh) {
    this->ism = ism;   // this->ism bu obyektning atributi
    this->yosh = yosh;
}
```

### 2.5. Destruktor (obyektning o'lishi)

**Destruktor** — obyekt xotiradan o'chib ketayotganda ishlaydigan eng oxirgi funksiyadir. Uning nomi `~` belgisi bilan boshlanadi.

```cpp
~Mashina() {
    cout << "[-] " << rusumi << " obyekti o'chirildi." << endl;
}
```
