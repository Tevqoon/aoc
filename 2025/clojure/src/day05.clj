(ns day05
  (:require [clojure.string :as str]))

(defn parse-interval [line]
  (mapv parse-long (str/split line #"-")))

(defn parse [input]
  (let [input            (str/trim input)
        [intervals nums] (mapv str/split-lines (str/split input #"\n\n"))
        intervals        (mapv parse-interval intervals)
        nums             (mapv parse-long nums)]
    [intervals nums]))

(def sample
  (parse "3-5
10-14
16-20
12-18

1
5
8
11
17
32"))

(def input (parse (slurp "../input/day05.txt")))

(defn in-any-interval? [intervals x]
  (some (fn [[a b]] (<= a x b)) intervals))

(defn part1 [[intervals numbers]]
  (count (filter (partial in-any-interval? intervals) numbers)))

(part1 sample)
(println (part1 input))

(defn insert-interval [sorted-intervals [a b]]
  (if-let [[c d] (peek sorted-intervals)]
    (if (<= a d)
      (conj (pop sorted-intervals) [c (max b d)])
      (conj sorted-intervals [a b]))
    [[a b]]))

(defn part2 [[intervals numbers]]
  (->>
    (sort intervals)
    (reduce insert-interval [])
    (map (fn [[a b]] (inc (- b a))))
    (apply +)))

(part2 sample)
(println (part2 input))
