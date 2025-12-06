(ns day06
  (:require [clojure.string :as str]))

(defn transpose [m]
  (if (empty? m) m
    (apply mapv vector m)))

(defn parse [input]
  (let [lines
        (->>
          (str/split-lines input)
          (mapv str/trim)
          (mapv (fn [l] (str/split l #" +"))))
        nums (transpose (mapv (partial mapv parse-long) (pop lines)))
        ops  (mapv (fn [x] (case x "+" + "*" *)) (peek lines))]
    [nums ops]))

(def sample (parse "123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  "))

(def input (parse (slurp "input/day06.txt")))

sample

(defn part1 [[nums ops]]
  (apply + (mapv (partial apply) ops nums)))

(part1 sample)
(println (part1 input))

(defn digits [n]
  (map #(read-string (str %)) (str n)))

(defn dcat
  "Concatenate a list of digits into a number."
  [ds]
  (reduce (fn [acc d] (+ (* 10 acc) d)) 0 ds))

(def digit-line
  (->> sample
    first
    last
    (map digits)))

(defn get-numbers [line]
  (loop [in-nums  (map digits line)
         out-nums []]
    (if (empty? in-nums)
      out-nums
      (recur
        (filter not-empty (mapv rest in-nums))
        (conj out-nums (dcat (mapv first in-nums)))))))

(dcat (mapv first [[6 2] [6] [7]]))
(filter not-empty (mapv rest [[6 2] [6] [7]]))

(defn part2 [[nums ops]]
  (apply + (mapv (partial apply) ops (mapv get-numbers nums))))

(mapv get-numbers (first sample))

(first sample)
