import art
# import the logo from the art file
print(art.logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# code to encode or decode a text
def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    # for decode one must subtract the shift_amount. So to combine encode and decode we can do one thing
    # if we multiply the shift_amount by -1 it will become negative
    # num1 + (-num2) = num1 - num2
    if encode_or_decode == "decode":
        shift_amount *= -1

    for letter in original_text:

        if letter not in alphabet:
            # if the user enters any symbol/space/number then we can't find it in the list so we keep it as it is.
            output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")


to_continue =True
# loop to keep the program in continuation until user says otherwise
while to_continue :
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)
    choice = input("Type 'yes' if you want to go again. Otherwise, type 'no'. ")
    if choice == "no":
        to_continue = False
        print("Goodbye!")
