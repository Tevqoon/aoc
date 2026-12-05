(ns day03
  (:require [clojure.string :as str]))

(defn parse 
  "Lines of numbers -> vec of vec of digits."
  [input]
  (->>
    input
    str/split-lines
    (mapv (fn [n] (map #(Character/digit % 10) n)))
    ))

(def sample
  (parse "987654321111111
811111111111119
234234234234278
818181911112111"))

(def input (->> "../input/day03.txt" slurp str/trim parse))

(defn dcat
  "Concatenate a list of digits into a number."
  [ds]
  (reduce (fn [acc d] (+ (* 10 acc) d)) 0 ds))

(def power 
  "Calculate the maximal power of (at most) n digits in a line of capacitors."
  (memoize
    (fn [n [x & xs]]
      (if (or (zero? n) (nil? x))
        '()
        (max-key dcat
          (conj (power (dec n) xs) x)
          (power n xs))))))

(defn solve
  "Calculate the power for each row and sum them up."
  [n]
  (fn [cells]
    (->>
      cells
      (map (partial power n))
      (map dcat)
      (apply +)
      )))

(def part1 (solve 2))

(part1 sample)
(println (part1 input))

(def part2 (solve 12))

(part2 sample)
(println (part2 input))
