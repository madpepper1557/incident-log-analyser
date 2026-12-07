import json

def analyse_logs(filename):
    with open(filename, "r") as file:
        total = 0
        info_count = 0
        error_count = 0
        skipped_count = 0

        errors_by_service = {}
        levels = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

        for line in file:
            parts = line.split()

            if len(parts) < 5:
                skipped_count += 1
                continue

            level = parts[2]

            if level not in levels:
                skipped_count += 1
                continue

        
            if level == "INFO":
                info_count += 1
            elif level == "ERROR":
                error_count += 1
                service = parts[3]
                if service not in errors_by_service:
                    errors_by_service[service] = 1
                else:
                    errors_by_service[service] += 1

            total += 1

        return {
            "total": total,
            "info_count": info_count,
            "error_count": error_count,
            "skipped_count": skipped_count,
            "errors_by_service": errors_by_service,
        }

def main():

    filename = input("Enter the log filename: ")

    try:        
        results = analyse_logs(filename.strip())
                
        for key, value in results.items():
            
            if key == "errors_by_service":
                print("Errors by service:")
                for service, count in value.items():
                    print(f"   {service}: {count}")
            else:
                print(f"{key}: {value}")

        with open("report.json", "w") as report_file:
            json.dump(results, report_file, indent=4)

    except FileNotFoundError:
        print("Could not find the log file. Check the filename.")

if __name__ == "__main__":
    main()