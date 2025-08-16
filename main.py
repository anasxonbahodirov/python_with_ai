from ai import ai
from single_news import news


def main():
    print("1. AI summary")
    print("2. News single")
    choice = input("Iltimos, tanlang (1 yoki 2): ")
    if choice == "1":
        ai()
        print("AI summary bajarildi.")
    elif choice == "2":
        result = news()
        print("News single natija:")
        print(result)
    else:
        print("Noto'g'ri tanlov. Faqat 1 yoki 2 ni kiriting.")

main()
