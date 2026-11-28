package main

import (
	"crypto/aes"
	"crypto/cipher"
	"crypto/des"
	"fmt"
)

func getBlockSize(keyLen, cipherType int) (int, error) {
	// ?
	key := make([]byte, keyLen)
	var block cipher.Block
	var err error
	switch cipherType {
	case typeAES:
		{
			block, err = aes.NewCipher(key)
		}
	case typeDES:
		{
			block, err = des.NewCipher(key)
		}
	default:
		err = fmt.Errorf("Undefeined chiper type: %v", cipherType)
	}
	if err != nil {
		return 0, err
	}
	return block.BlockSize(), nil
}
