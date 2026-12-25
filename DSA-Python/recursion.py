def done(count):
    if count == 4:
        return
    print(count)
    count += 1
    done(count)

done(0)