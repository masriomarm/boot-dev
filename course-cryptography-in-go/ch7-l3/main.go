package main

func padWithZeros(block []byte, desiredSize int) []byte {
	// ?
	// blockRet := make([]byte, 0, desiredSize)
	// blockRet = append(blockRet, block...)
	// padBlock := make([]byte, desiredSize-len(block))
	// blockRet = append(blockRet, padBlock...)

	blockRet := make([]byte, desiredSize)
	copy(blockRet, block)
	return blockRet
}
