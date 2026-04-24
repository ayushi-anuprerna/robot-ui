robot_data = []

useragent = input("enter bots: ")
disallow = []
disallow = input("enter urls you want to disallow with space between them: ").split()
allow = []
allow = input("enter urls you want to allow with space between them: ").split()
sitemap = input("enter sitemap: ")

print(f"Useragent : {useragent}")
robot_data.append(f"Useragent : {useragent}")

if disallow:
    for urls in disallow:
        print(f"Disallow : {urls}")
        robot_data.append(f"Disallow : {urls}")
else:
    print(f"Disallow : ")
    robot_data.append(f"Disallow : ")

if allow:
    for urls in allow:
        print(f"Allow : {urls}")
        robot_data.append(f"Allow : {urls}")
else:
    print(f"Allow : ")
    robot_data.append(f"Allow : ")

print("")
robot_data.append("")

print(f"Sitemap : {sitemap}")
robot_data.append(f"Sitemap : {sitemap}")

with open ("robots.txt", "w", encoding="utf-8") as f:
    for line in robot_data:
        f.write(str(line) + "\n")
