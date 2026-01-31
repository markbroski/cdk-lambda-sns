$env.AWS_PROFILE = 'broski_acct'
$env.AWS_REGION = 'us-east-1'
$env.AWS_DEFAULT_REGION = 'us-east-1'
$env.NODE_OPTIONS = "--no-deprecation"

const project_dir = path self | path dirname
def fe [name: string] {
  fd -e feature $name | fzf | hx $in
}
def se [name: string] {
  fd -e py $name features/steps  | fzf | hx $in
}
def pe [name: string] {
  fd -e py $name | fzf | hx $in
}
