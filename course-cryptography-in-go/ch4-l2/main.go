package main

import "strings"

func encrypt(plaintext string, key int) string {
	// ?
	return crypt(plaintext, key)
}

func decrypt(ciphertext string, key int) string {
	// ?
	keyRev := key * -1
	return crypt(ciphertext, keyRev)

}

func crypt(text string, key int) string {
	// ?
	charsEncrypted := make([]string, len(text))
	for indx, char := range text {
		charReplace := getOffsetChar(rune(char), key)
		charsEncrypted[indx] = charReplace
	}
	return strings.Join(charsEncrypted, "")
}

func getOffsetChar(c rune, offset int) string {
	const alphabet = "abcdefghijklmnopqrstuvwxyz"
	const MAX_LEN = len(alphabet)
	ret := ""
	indcies := map[rune]int{
		'a': 0,
		'b': 1,
		'c': 2,
		'd': 3,
		'e': 4,
		'f': 5,
		'g': 6,
		'h': 7,
		'i': 8,
		'j': 9,
		'k': 10,
		'l': 11,
		'm': 12,
		'n': 13,
		'o': 14,
		'p': 15,
		'q': 16,
		'r': 17,
		's': 18,
		't': 19,
		'u': 20,
		'v': 21,
		'w': 22,
		'x': 23,
		'y': 24,
		'z': 25,
	}
	index, exists := indcies[c]
	if exists {
		indexAlt := index
		if offset >= 0 {
			indexAlt += offset
		} else {
			indexAlt += (MAX_LEN + (offset % MAX_LEN))
		}
		indexAlt %= MAX_LEN
		ret = string(alphabet[indexAlt])
	}
	return ret
}
