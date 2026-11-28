package main

func deriveRoundKey(masterKey [4]byte, roundNumber int) [4]byte {
	// ?
	var ret [4]byte
	for index := 0; index < 4; index++ {
		ret[index] = masterKey[index] ^ byte(roundNumber)
	}
	return ret
}
