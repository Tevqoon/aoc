(ns day03
  (:require [clojure.string :as str]))

(defn digits [n]
  "Reads a string of digits into a vector of digits"
  (map #(read-string (str %)) n))

(defn parse [input]
  (->>
    input
    str/split-lines
    (map digits)
    ))

(def sample
  (parse "987654321111111
811111111111119
234234234234278
818181911112111"))

(def input (->> "input/day03.txt" slurp str/trim parse))

(defn make-pairs [row]
  "Naive quadratic solution for part 1"
  (loop [others row
         pairs  []]
    (if-let [[elem & others] others]
      (recur others (apply conj pairs (map (fn [x] [elem x]) others)))
      pairs)))

(defn numerify [[a b]]
  (+ (* 10 a) b))

(defn process-line [row]
  (->>
    row
    make-pairs
    (map numerify)
    (apply max)))


(process-line (first sample))

(defn part1-old [cells]
  (->>
    cells
    (map process-line)
    (apply +)
    )
  )

;; (part1 sample)
(part1 input)

;;; Part 2 will require simple dynamic programming. Question is how best to do it in Clojure
;;; Seems like the memoize function

;; A possibility to avoid the `def memoize fn` pattern
;; (defmacro defn-memo [name & body]
;;   `(def ~name (memoize (fn ~@body))))

(defn dcat [ds]
  (reduce (fn [acc d] (+ (* 10 acc) d)) 0 ds))

(def power
  (memoize
    (fn [n [x & xs]]
      (if (or (zero? n) (nil? x))
        '()
        (max-key dcat
          (conj (power (dec n) xs) x)
          (power n xs))))))

(map (fn [x] (power 2 x)) sample)
(power 12 (first sample))

(defn part1 [cells]
  (->>
    cells
    (map (fn [xs] (power 2 xs)))
    (map dcat)
    (apply +)
    ))

(part1 sample)

(defn part2 [cells]
  (->>
    cells
    (map (fn [xs] (power 12 xs)))
    (map dcat)
    (apply +)
    ))

(part2 sample)
(println (part2 input))
