#lang racket
;;; Leaf structure
(define (make-leaf symbol weight) (list 'leaf symbol weight))
(define (leaf? object) (eq? (car object) 'leaf))
(define (symbol-leaf object) (cadr object))
(define (weight-leaf object) (caddr object))

;;; Node structure
(define (make-code-tree left right)
	(list left 
              right
              (append (symbols left) (symbols right))
              (+ (weight left) (weight right))))
(define (left-branch tree) (car tree))
(define (right-branch tree) (cadr tree))
(define (symbols tree)
	(if (leaf? tree)
            (list (symbol-leaf tree))
            (caddr tree)))
(define (weight tree)
	(if (leaf? tree)
            (weight-leaf tree)
            (cadddr tree)))



(define a (make-leaf 'A 8))
(define b (make-leaf 'B 4))
(define c (make-leaf 'C 3))

(define ab (make-code-tree a b))
(define abc (make-code-tree ab c))

ab
abc