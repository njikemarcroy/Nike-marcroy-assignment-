# Njike Marc-Roy Tchouateun — Dinner Invitation Program (Tasks 3-4 to 3-7)
# 3-4: create an initial guest list
invite_list = ["Brusco", "Krotal", "Charlotte Dipanda"]
# send first round of invitations
for guest in invite_list:
    print("Hello " + guest + ", you are invited to join me for dinner.")
    print()
    # 3-5: one person can't attend
    print(invite_list[1] + " informed me that he will not be available.")
    # replace the unavailable guest
    invite_list[1] = "Pascal Siakam"
    # send updated invitations
    for guest in invite_list:
        print("Hello " + guest + ", you are still invited to dinner.")
    print()
    # 3-6: more space found
    print("Great news! A larger dining table has been secured!")
    # adding more well-known Cameroonian names
    invite_list.insert(0, "Reniss")  # add at the start
    invite_list.insert(len(invite_list) // 2, "Mink's")  # add in the middle
    invite_list.append("Muriel Blanche")  # add at the end
    # send invites again
    for guest in invite_list:
        print("Greetings " + guest + ", please join me for the dinner event.")
    print()
    # 3-7: only two guests can be invited
    print("Unfortunately, the new table won't arrive. I must reduce the list to two guest")
    while len(invite_list) > 2:
        removed_name = invite_list.pop()
    print("Apologies " + removed_name + ", I can no longer invite you to the dinner.")
    print()
    # final two guests
    for guest in invite_list:
        print("Hello " + guest + ", you remain invited!")
    # empty the final list
    del invite_list[0]
    del invite_list[0]
    print()
    print(invite_list)  # should output []
