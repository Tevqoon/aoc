#lang racket
(require "common.rkt")

(define input (sort (map (curry apply +)
                         (gather (map string->number
                                      (file->lines "../input/01.txt"))))
                    >))

(writeln (car input))
(writeln (apply + (take input 3)))
