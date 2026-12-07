from config import NUM_TOSSES, TEMPLATE_REPORT, DATA_FILE, SUCCESS
from analytics import Research

def main():
    research = Research(DATA_FILE)
    data = research.file_reader()
    print(data)

    analysis = Research.Analytics(data)

    eagle, tails = analysis.counts()
    print(eagle, tails)

    percent_eagle, percent_tails = analysis.fractions(eagle, tails)
    print(f"{percent_eagle:.4f} {percent_tails:.4f}")

    random_predictions = analysis.predict_random(NUM_TOSSES)
    print(random_predictions)

    last_prediction = analysis.predict_last()
    print(last_prediction)

    predicted_eagles = sum(p[0] for p in random_predictions)
    predicted_tails = sum(p[1] for p in random_predictions)

    total = eagle + tails
    report = TEMPLATE_REPORT.format(
        total = total,
        tails = tails,
        eagle = eagle,
        percent_tails = percent_tails,
        percent_eagle = percent_eagle,
        steps = NUM_TOSSES,
        predicted_tails = predicted_tails,
        predicted_eagles = predicted_eagles
    )

    analysis.save_file(report, "report", "txt")

    research.send_telegram_message(SUCCESS)

if __name__ == "__main__":
    main()