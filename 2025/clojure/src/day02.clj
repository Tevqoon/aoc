(ns day02
  (:require [clojure.string :as str]))

(defn parse [input]
  (->>
    (str/split
      input
      #",")
    (map (fn [line]
           (->>
             (str/split line #"-")
             (map parse-long))))))

(def sample (parse "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"))

(def input (->> "../input/day02.txt" slurp str/trim parse))

(defn repeated? [num]
  (let [digits (str num)
        len    (count digits)]
    (apply = (split-at (quot len 2) digits))))

(defn process-range [predicate]
  (fn [[start end]]
    "Return all repeated digits in the given range"
    (filter predicate (range start (inc end)))))

(defn part1 [pairs]
  (->>
    pairs
    (map (process-range repeated?))
    flatten
    (apply +)
    ))

(println "Part 1: " (part1 input))

(defn multirepeated? [num]
  "Split number into all possible subsequences, check if any are repetitions."
  (let [digits (str num)
        len    (count digits)]
    (->>
      (range 1 len)
      (map (fn [n] (apply = (partition-all n digits))))
      (some true?))
    ))

(multirepeated? 121212)

(defn part2 [pairs]
  (->>
    pairs
    (map (process-range multirepeated?))
    flatten
    (apply +)
    ))

;; slow
(println "Part 2: " (part2 input))
