import requests
from bs4 import BeautifulSoup

# Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']


# Ваш код
def main():
    url = 'https://habr.com/ru/articles/'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        print("Загружаем страницу со статьями...")
        # Получаем HTML-код страницы
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Проверяем успешность запроса

        # Парсим HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # Находим все статьи
        articles = soup.find_all('article')
        print(f"Найдено статей на странице: {len(articles)}")

        print("\nСтатьи, содержащие ключевые слова:")
        print("-" * 80)

        found_articles = 0

        for article in articles:
            # Извлекаем заголовок
            title_element = article.find('h2') or article.find('h3') or article.find('a', class_='tm-title__link')
            if not title_element:
                continue

            title = title_element.get_text().strip()

            # Извлекаем ссылку
            link_element = title_element if title_element.name == 'a' else title_element.find('a')
            if link_element and link_element.get('href'):
                link = link_element.get('href')
                # Если ссылка относительная, делаем абсолютной
                if link.startswith('/'):
                    link = 'https://habr.com' + link
            else:
                link = "Ссылка не найдена"

            # Извлекаем дату
            date_element = article.find('time')
            if date_element and date_element.get('datetime'):
                date = date_element.get('datetime').split('T')[0]
            else:
                date = 'Неизвестно'

            # Собираем весь текст для поиска ключевых слов
            search_text = ""

            # Добавляем заголовок
            search_text += title.lower() + " "

            # Добавляем preview-текст
            preview_element = article.find('div', class_='article-formatted-body') or article.find('div',
                                                                                                   class_='tm-article-body')
            if preview_element:
                search_text += preview_element.get_text().lower() + " "

            # Добавляем хаблы (теги)
            hubs = article.find_all('a', class_='tm-article-snippet__hubs-item-link')
            for hub in hubs:
                search_text += hub.get_text().lower() + " "

            # Проверяем наличие ключевых слов
            if any(keyword.lower() in search_text for keyword in KEYWORDS):
                print(f"{date} – {title} – {link}")
                found_articles += 1

        if found_articles == 0:
            print("Статьи с указанными ключевыми словами не найдены.")
        else:
            print(f"\nНайдено подходящих статей: {found_articles}")

    except requests.RequestException as e:
        print(f"Ошибка при запросе к странице: {e}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()