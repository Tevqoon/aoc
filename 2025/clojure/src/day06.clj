(ns day06
  (:require [clojure.string :as str]))

(defn transpose [m]
  (if (empty? m) m
    (apply mapv vector m)))

(defn parse1 [input]
  (let [lines (->>
                input
                str/split-lines
                (mapv str/trim)
                (mapv (fn [l] (str/split l #" +"))))
        nums  (transpose (mapv (partial mapv parse-long) (pop lines)))
        ops   (mapv (fn [x] (case x "+" + "*" *)) (peek lines))]
    [nums ops]))

(def sample "123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  ")
(def input (slurp "../input/day06.txt"))

(defn part1 [input]
  (let [[nums ops] (parse1 input)]
    (apply + (mapv (partial apply) ops nums))))

(part1 sample)
(println (part1 input))

;;; Part 2

(defn digits [n]
  (map #(read-string (str %)) (str n)))

(defn dcat [ds]
  (reduce (fn [acc d] (+ (* 10 acc) d)) 0 ds))

(defn all-space? [xs]
  (every? (partial = \space) xs))

(defn parse2 [input]
  (->>
    input
    str/split-lines
    transpose
    (partition-by all-space?)
    (filter #(not (all-space? (first %))))))

(defn lossy-read [chars]
  (->>
    chars
    (drop-while (partial = \space))
    (map #(Character/digit % 10))
    (take-while (partial not= -1))
    dcat))

(defn compute-chunk [chunk]
  (let [op (case (last (first chunk)) \+ + \* *)]
    (apply op (map lossy-read chunk))))

(map compute-chunk (parse2 sample))

(defn part2 [input]
  (->>
    input
    parse2
    (map compute-chunk)
    (apply +)))

(part2 sample)
(println (part2 input))



